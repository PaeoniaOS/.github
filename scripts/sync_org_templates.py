#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Explicit manifest-driven org template synchronizer from PaeoniaOS/.github to PaeoniaOS-Devices/.github."""

from __future__ import annotations

import argparse
import json
import os
import stat
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

if __package__:
    from . import hygiene_common
else:
    import hygiene_common  # type: ignore[no-redef]

_MIDDLE_DOTS = ("\u00b7", "\u30fb")
_VALID_MODES = ("copy", "transform")


class SyncError(ValueError):
    """Raised when org-sync manifest validation, path safety, or atomic sync fails."""


@dataclass(frozen=True)
class _PlanItem:
    rel: str
    dst_path: Path
    payload: bytes
    mode: int


@dataclass(frozen=True)
class _PendingItem:
    rel: str
    dst_path: Path
    payload: bytes
    mode: int
    existed: bool
    backup: bytes | None
    orig_mode: int | None


@dataclass(frozen=True)
class _CommittedItem:
    dst_path: Path
    existed: bool
    backup: bytes | None
    orig_mode: int | None


def _safe_rel(root: Path, rel_path: str, label: str) -> Path:
    try:
        return hygiene_common.ensure_safe_repo_path(root, rel_path)
    except hygiene_common.PathSafetyError as exc:
        raise SyncError(f"Unsafe {label} path {rel_path!r}: {exc}") from exc


def _load_manifest(source_root: Path, manifest_path: Path | None) -> dict[str, Any]:
    if manifest_path is None:
        safe_path = _safe_rel(source_root, "org-sync/sync-manifest.json", "manifest")
    else:
        if os.path.islink(manifest_path):
            raise SyncError(f"Symlink manifest path rejected: {manifest_path}")
        safe_path = manifest_path
    if not safe_path.is_file():
        raise SyncError(f"Manifest file not found: {safe_path}")
    try:
        data = json.loads(safe_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SyncError(f"Invalid manifest JSON ({safe_path}): {exc}") from exc
    if not isinstance(data, dict):
        raise SyncError("Manifest must be a top-level JSON object")
    if data.get("schema_version") != 1:
        raise SyncError(f"Unsupported manifest schema_version: {data.get('schema_version')!r}")
    templates = data.get("templates")
    preserved = data.get("preserved_target_only")
    if not isinstance(templates, list) or not templates:
        raise SyncError("Manifest 'templates' must be a non-empty list")
    if not isinstance(preserved, list) or not all(isinstance(p, str) for p in preserved):
        raise SyncError("Manifest 'preserved_target_only' must be a list of strings")
    _validate_manifest_entries(templates, preserved)
    return data


def _validate_template_entry(idx: int, entry: Any, seen_tpl: set[str]) -> None:
    if not isinstance(entry, dict):
        raise SyncError(f"templates[{idx}] must be an object")
    rel = entry.get("path")
    mode = entry.get("mode")
    if not isinstance(rel, str) or not rel:
        raise SyncError(f"templates[{idx}].path must be a non-empty string")
    if rel in seen_tpl:
        raise SyncError(f"Duplicate template path in manifest: {rel!r}")
    seen_tpl.add(rel)
    if mode not in _VALID_MODES:
        raise SyncError(f"templates[{idx}].mode must be one of {_VALID_MODES}, got {mode!r}")
    if mode != "transform":
        return
    reps = entry.get("replacements")
    if not isinstance(reps, list) or not reps:
        raise SyncError(f"templates[{idx}] transform mode requires non-empty replacements")
    for ridx, rep in enumerate(reps):
        if not isinstance(rep, dict) or not isinstance(rep.get("old"), str) or not rep["old"]:
            raise SyncError(f"templates[{idx}].replacements[{ridx}].old must be a non-empty string")
        if not isinstance(rep.get("new"), str):
            raise SyncError(f"templates[{idx}].replacements[{ridx}].new must be a string")


def _validate_manifest_entries(templates: list[Any], preserved: list[str]) -> None:
    seen_tpl: set[str] = set()
    for idx, entry in enumerate(templates):
        _validate_template_entry(idx, entry, seen_tpl)

    seen_pres: set[str] = set()
    for rel in preserved:
        if not rel or rel in seen_pres:
            raise SyncError(f"Invalid or duplicate preserved_target_only path: {rel!r}")
        if rel in seen_tpl:
            raise SyncError(f"Path cannot appear in both templates and preserved_target_only: {rel!r}")
        seen_pres.add(rel)


def _render_template(source_root: Path, entry: dict[str, Any]) -> tuple[bytes, int]:
    rel = entry["path"]
    src_path = _safe_rel(source_root, rel, "source")
    if not src_path.is_file():
        raise SyncError(f"Missing source template file: {rel}")
    src_mode = stat.S_IMODE(src_path.lstat().st_mode)
    raw = src_path.read_bytes()
    if entry["mode"] == "copy":
        rendered = raw
    else:
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise SyncError(f"Transform source is not valid UTF-8: {rel}") from exc
        for rep in entry["replacements"]:
            if rep["old"] not in text:
                raise SyncError(f"Transform pattern not found in {rel}: {rep['old']!r}")
            text = text.replace(rep["old"], rep["new"])
        rendered = text.encode("utf-8")

    try:
        rendered_txt = rendered.decode("utf-8")
    except UnicodeDecodeError:
        return rendered, src_mode
    if any(ch in rendered_txt for ch in _MIDDLE_DOTS):
        raise SyncError(f"Forbidden middle dot detected in rendered template: {rel}")
    if rel == ".github/workflows/pr-assistant.yml" and "checkout" in rendered_txt.lower():
        raise SyncError("Forbidden 'checkout' token detected in rendered pr-assistant.yml")
    return rendered, src_mode


def _prepare_plan(
    source_root: Path,
    target_root: Path,
    manifest_path: Path | None,
) -> tuple[list[_PlanItem], list[str]]:
    if not source_root.is_dir():
        raise SyncError(f"Source directory not found: {source_root}")
    if not target_root.is_dir():
        raise SyncError(f"Target directory not found: {target_root}")
    manifest = _load_manifest(source_root, manifest_path)
    plan: list[_PlanItem] = []
    for entry in manifest["templates"]:
        rel = entry["path"]
        rendered, src_mode = _render_template(source_root, entry)
        dst_path = _safe_rel(target_root, rel, "target")
        plan.append(_PlanItem(rel=rel, dst_path=dst_path, payload=rendered, mode=src_mode))
    preserved: list[str] = []
    for rel in manifest["preserved_target_only"]:
        _safe_rel(target_root, rel, "preserved_target")
        preserved.append(rel)
    return plan, preserved


def check_sync(
    source_root: Path,
    target_root: Path,
    manifest_path: Path | None = None,
) -> dict[str, Any]:
    """Verify zero drift between rendered source templates and target repository."""
    plan, preserved = _prepare_plan(source_root, target_root, manifest_path)
    drifts: list[str] = []
    for item in plan:
        if not os.path.lexists(item.dst_path):
            drifts.append(f"missing_target:{item.rel}")
            continue
        if os.path.islink(item.dst_path) or not item.dst_path.is_file():
            drifts.append(f"invalid_target_type:{item.rel}")
            continue
        if item.dst_path.read_bytes() != item.payload:
            drifts.append(f"template_drift:{item.rel}")
    return {
        "ok": len(drifts) == 0,
        "mode": "check",
        "templates_count": len(plan),
        "preserved_count": len(preserved),
        "drifts": drifts,
    }


def _ensure_parent_dirs(target_root: Path, parent: Path, created_dirs: list[Path]) -> None:
    real_root = Path(os.path.realpath(str(target_root)))
    missing: list[Path] = []
    cur = parent
    while cur != real_root and cur != target_root and not os.path.lexists(cur):
        missing.append(cur)
        if cur.parent == cur:
            break
        cur = cur.parent
    for directory in reversed(missing):
        directory.mkdir(exist_ok=True)
        if directory not in created_dirs:
            created_dirs.append(directory)


def _cleanup_created_dirs(created_dirs: list[Path]) -> None:
    for directory in reversed(created_dirs):
        try:
            directory.rmdir()
        except OSError:
            pass


def _write_staged_temp(
    dst_path: Path,
    payload: bytes,
    mode: int,
    *,
    target_root: Path | None = None,
    created_dirs: list[Path] | None = None,
) -> Path:
    if target_root is not None and created_dirs is not None:
        _ensure_parent_dirs(target_root, dst_path.parent, created_dirs)
    else:
        dst_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{dst_path.name}.", suffix=".sync.tmp", dir=str(dst_path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
            os.fchmod(handle.fileno(), stat.S_IMODE(mode))
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise
    return tmp_path


def _rollback_committed(committed: list[_CommittedItem], created_dirs: list[Path]) -> None:
    for item in reversed(committed):
        try:
            if item.existed and item.backup is not None and item.orig_mode is not None:
                tmp_restore = _write_staged_temp(item.dst_path, item.backup, item.orig_mode)
                os.replace(tmp_restore, item.dst_path)
            elif not item.existed and item.dst_path.exists():
                item.dst_path.unlink()
        except OSError:
            pass
    _cleanup_created_dirs(created_dirs)


def _build_pending_items(plan: list[_PlanItem]) -> list[_PendingItem]:
    pending: list[_PendingItem] = []
    for item in plan:
        existed = os.path.lexists(item.dst_path)
        if not existed:
            pending.append(_PendingItem(item.rel, item.dst_path, item.payload, item.mode, False, None, None))
            continue
        if os.path.islink(item.dst_path) or not item.dst_path.is_file():
            raise SyncError(f"Refusing to overwrite non-regular target file: {item.rel}")
        current = item.dst_path.read_bytes()
        orig_mode = stat.S_IMODE(item.dst_path.lstat().st_mode)
        if current == item.payload and orig_mode == item.mode:
            continue
        pending.append(_PendingItem(item.rel, item.dst_path, item.payload, item.mode, True, current, orig_mode))
    return pending


def apply_sync(
    source_root: Path,
    target_root: Path,
    manifest_path: Path | None = None,
    *,
    before_replace_hook: Callable[[str, Path, Path], None] | None = None,
) -> dict[str, Any]:
    """Atomically synchronize all declared templates with full transactional rollback on failure."""
    plan, preserved = _prepare_plan(source_root, target_root, manifest_path)
    pending = _build_pending_items(plan)
    created_dirs: list[Path] = []
    staged: list[tuple[_PendingItem, Path]] = []
    committed: list[_CommittedItem] = []
    try:
        for item in pending:
            tmp_path = _write_staged_temp(
                item.dst_path,
                item.payload,
                item.mode,
                target_root=target_root,
                created_dirs=created_dirs,
            )
            staged.append((item, tmp_path))
        for item, tmp_path in staged:
            if before_replace_hook is not None:
                before_replace_hook(item.rel, tmp_path, item.dst_path)
            os.replace(tmp_path, item.dst_path)
            committed.append(_CommittedItem(item.dst_path, item.existed, item.backup, item.orig_mode))
    except Exception:
        for _, tmp_path in staged:
            if tmp_path.exists():
                tmp_path.unlink()
        _rollback_committed(committed, created_dirs)
        raise

    return {
        "ok": True,
        "mode": "apply",
        "templates_count": len(plan),
        "updated": [item.rel for item in pending],
        "preserved_count": len(preserved),
    }


def build_parser() -> argparse.ArgumentParser:
    default_source = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description="Sync shared org templates from PaeoniaOS/.github")
    ap.add_argument("--source", type=Path, default=default_source, help="Source .github repository root")
    ap.add_argument("--target", type=Path, required=True, help="Target .github repository root")
    ap.add_argument("--manifest", type=Path, default=None, help="Explicit path to sync-manifest.json")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Verify zero template drift")
    mode.add_argument("--apply", action="store_true", help="Atomically apply templates to target")
    ap.add_argument("--json", action="store_true", help="Emit structured JSON output")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = (
            apply_sync(args.source, args.target, args.manifest)
            if args.apply
            else check_sync(args.source, args.target, args.manifest)
        )
    except (SyncError, OSError) as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False, indent=2))
        else:
            print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 1
    if not report["ok"]:
        for item in report["drifts"]:
            print(f"FAIL: {item}", file=sys.stderr)
        return 1
    if report["mode"] == "apply":
        print(
            f"PAEONIA_ORG_SYNC_APPLY=PASS templates={report['templates_count']} "
            f"updated={len(report['updated'])} preserved={report['preserved_count']}"
        )
    else:
        print(
            f"PAEONIA_ORG_SYNC_CHECK=PASS templates={report['templates_count']} "
            f"preserved={report['preserved_count']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
