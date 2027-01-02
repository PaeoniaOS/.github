#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Explicit SVG asset manifest verifier and ecosystem summary renderer for PaeoniaOS/.github."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable

_MIDDLE_DOTS = ("\u00b7", "\u30fb")
_ASSET_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,127}$")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_SVG_TAG_RE = re.compile(r"^\s*(?:<\?xml[^>]*\?>\s*)?(?:<!--.*?-->\s*)*<svg\b", re.S | re.I)


class ManifestError(ValueError):
    """Raised when brand manifest verification, safety checks, or atomic writes fail."""


def ensure_safe_rel_path(root: Path, rel_path: str) -> Path:
    """Resolve a repository-relative path within root, rejecting escapes and any symlink hop."""
    if not isinstance(rel_path, str) or not rel_path or rel_path.startswith(("/", "\\", "~")):
        raise ManifestError(f"Unsafe relative path: {rel_path!r}")
    root_abs = root.resolve(strict=False)
    parts = Path(rel_path).parts
    if any(part in ("", ".", "..") for part in parts):
        raise ManifestError(f"Path traversal component rejected: {rel_path!r}")
    cur = root_abs
    for part in parts:
        cur = cur / part
        if cur.is_symlink():
            raise ManifestError(f"Symlink rejected in asset path: {rel_path!r}")
    resolved = cur.resolve(strict=False)
    try:
        resolved.relative_to(root_abs)
    except ValueError as exc:
        raise ManifestError(f"Resolved path escapes repository root: {rel_path!r}") from exc
    return cur


def reject_symlink_path(path: Path) -> Path:
    """Reject symlink target or symlink ancestor for an external path."""
    raw = Path(os.path.abspath(str(path)))
    cur = Path(raw.anchor)
    for part in raw.parts[1:]:
        cur = cur / part
        if cur.is_symlink():
            raise ManifestError(f"Symlink rejected in path: {cur}")
    return raw


def atomic_write_text(
    path: Path,
    content: str,
    *,
    before_replace_hook: Callable[[Path], None] | None = None,
) -> None:
    """Atomically write UTF-8 text via sibling temporary file with clean rollback on failure."""
    safe_path = reject_symlink_path(path)
    safe_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=f".{safe_path.name}.", suffix=".tmp", dir=str(safe_path.parent))
        tmp_path = Path(tmp_name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
        except Exception:
            if tmp_path.exists():
                tmp_path.unlink()
            raise
        if before_replace_hook is not None:
            before_replace_hook(tmp_path)
        os.replace(tmp_path, safe_path)
        tmp_path = None
    finally:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()


def read_json_object(path: Path, *, root: Path | None = None) -> dict[str, Any]:
    """Read and parse a UTF-8 JSON object while rejecting symlinks and root escapes."""
    if root is not None:
        rel = os.path.relpath(str(path), str(root)).replace("\\", "/")
        safe = ensure_safe_rel_path(root, rel)
    else:
        safe = reject_symlink_path(path)
    if not safe.is_file():
        raise ManifestError(f"JSON file not found: {safe}")
    try:
        data = json.loads(safe.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ManifestError(f"Invalid JSON in {safe}: {exc}") from exc
    if not isinstance(data, dict):
        raise ManifestError(f"Expected top-level JSON object in {safe}")
    return data


def _validate_svg_asset(root: Path, entry: Any, idx: int, seen: dict[str, set[str]]) -> list[str]:
    errors: list[str] = []
    ctx = f"assets[{idx}]"
    if not isinstance(entry, dict):
        return [f"{ctx}: must be an object"]

    aid = entry.get("id")
    src = entry.get("source_path")
    dst = entry.get("docs_target")
    digest = entry.get("sha256")
    size = entry.get("bytes")

    if not isinstance(aid, str) or not _ASSET_ID_RE.match(aid):
        errors.append(f"{ctx}: invalid id {aid!r}")
    elif aid in seen["id"]:
        errors.append(f"{ctx}: duplicate id {aid!r}")
    else:
        seen["id"].add(aid)

    if not isinstance(src, str) or not src.endswith(".svg"):
        errors.append(f"{ctx}: source_path must end with .svg (got {src!r})")
        return errors
    if src in seen["source_path"]:
        errors.append(f"{ctx}: duplicate source_path {src!r}")
    seen["source_path"].add(src)

    if not isinstance(dst, str) or not dst.startswith("docs/public/") or not dst.endswith(".svg") or ".." in Path(dst).parts:
        errors.append(f"{ctx}: invalid docs_target {dst!r}")
    elif dst in seen["docs_target"]:
        errors.append(f"{ctx}: duplicate docs_target {dst!r}")
    else:
        seen["docs_target"].add(dst)

    try:
        svg_path = ensure_safe_rel_path(root, src)
    except ManifestError as exc:
        errors.append(f"{ctx}: {exc}")
        return errors

    if not svg_path.is_file():
        errors.append(f"{ctx}: missing SVG asset {src}")
        return errors

    raw = svg_path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        errors.append(f"{ctx}: non-UTF-8 SVG {src}")
        return errors
    if not _SVG_TAG_RE.match(text):
        errors.append(f"{ctx}: file does not start with valid <svg> element: {src}")
    if any(ch in text for ch in _MIDDLE_DOTS):
        errors.append(f"{ctx}: forbidden middle dot in SVG {src}")

    actual_sha = hashlib.sha256(raw).hexdigest()
    if not isinstance(digest, str) or not _SHA256_RE.match(digest) or digest != actual_sha:
        errors.append(f"{ctx}: sha256 mismatch for {src} (manifest={digest!r}, actual={actual_sha})")
    if not isinstance(size, int) or size != len(raw):
        errors.append(f"{ctx}: byte length mismatch for {src} (manifest={size!r}, actual={len(raw)})")
    return errors


def _find_undeclared_svgs(root: Path, declared_sources: set[str]) -> list[str]:
    brand_dir = root / "brand"
    if not brand_dir.is_dir():
        return []
    undeclared: list[str] = []
    for svg in sorted(brand_dir.rglob("*.svg")):
        rel = svg.relative_to(root).as_posix()
        if rel not in declared_sources:
            undeclared.append(f"undeclared_svg_asset:{rel}")
    return undeclared


def verify_manifest(root: Path, manifest_path: Path | None = None) -> tuple[list[str], int]:
    """Validate brand/manifest.json entries and verify complete coverage of brand/**/*.svg."""
    mpath = manifest_path or (root / "brand" / "manifest.json")
    try:
        manifest = read_json_object(mpath, root=root if manifest_path is None else None)
    except ManifestError as exc:
        return [str(exc)], 0

    errors: list[str] = []
    if manifest.get("schema_version") != 1:
        errors.append(f"schema_version must be 1 (got {manifest.get('schema_version')!r})")
    assets = manifest.get("assets")
    if not isinstance(assets, list) or not assets:
        return errors + ["assets must be a non-empty list"], 0

    seen: dict[str, set[str]] = {"id": set(), "source_path": set(), "docs_target": set()}
    for idx, entry in enumerate(assets):
        errors.extend(_validate_svg_asset(root, entry, idx, seen))

    errors.extend(_find_undeclared_svgs(root, seen["source_path"]))
    return errors, len(assets)


def refresh_manifest(root: Path, manifest_path: Path | None = None) -> int:
    """Recompute sha256 and bytes for explicitly declared entries and write atomically."""
    mpath = manifest_path or (root / "brand" / "manifest.json")
    manifest = read_json_object(mpath, root=root if manifest_path is None else None)
    assets = manifest.get("assets")
    if not isinstance(assets, list) or not assets:
        raise ManifestError("assets must be a non-empty list")
    for entry in assets:
        if not isinstance(entry, dict) or not isinstance(entry.get("source_path"), str):
            raise ManifestError(f"Invalid asset entry: {entry!r}")
        svg_path = ensure_safe_rel_path(root, entry["source_path"])
        if not svg_path.is_file():
            raise ManifestError(f"Missing SVG asset: {entry['source_path']}")
        raw = svg_path.read_bytes()
        entry["sha256"] = hashlib.sha256(raw).hexdigest()
        entry["bytes"] = len(raw)
    atomic_write_text(mpath, json.dumps(manifest, indent=2) + "\n")
    return len(assets)


def build_ecosystem_summary(devices_json_path: Path) -> dict[str, Any]:
    """Build deterministic ecosystem summary payload from PaeoniaOS/devices catalog/devices.json."""
    catalog = read_json_object(devices_json_path)
    socs = catalog.get("socs")
    devices = catalog.get("devices")
    if not isinstance(socs, list) or not isinstance(devices, list):
        raise ManifestError("Invalid devices catalog: expected 'socs' and 'devices' lists")
    maintained = [d for d in devices if isinstance(d, dict) and d.get("maintained") is True]
    incubating = [d for d in devices if isinstance(d, dict) and d.get("maintained") is not True]
    public_socs = [
        s["id"]
        for s in socs
        if isinstance(s, dict) and s.get("bsp_visibility") == "public" and s.get("kernel_visibility") == "public"
    ]
    candidates = catalog.get("candidates", [])
    shared_pools = catalog.get("shared_pools", [])
    return {
        "schema_version": 1,
        "soc_count": len(socs),
        "device_count": len(devices),
        "maintained_count": len(maintained),
        "incubating_count": len(incubating),
        "candidate_count": len(candidates) if isinstance(candidates, list) else 0,
        "shared_pool_count": len(shared_pools) if isinstance(shared_pools, list) else 0,
        "public_silicon_platforms": public_socs,
        "summary_en": (
            f"{len(socs)} SoCs / {len(devices)} confirmed devices "
            f"({len(maintained)} actively maintained, {len(incubating)} community & incubating)"
        ),
        "summary_zh": (
            f"{len(socs)} 个芯片平台 / {len(devices)} 台确认机型"
            f"（{len(maintained)} 台主力实机维护、{len(incubating)} 台社区与孵化设备）"
        ),
    }


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description="Verify brand/manifest.json and render data-driven ecosystem summaries")
    ap.add_argument("--root", type=Path, default=default_root, help="Repository root directory")
    ap.add_argument("--manifest", type=Path, default=None, help="Path to brand/manifest.json")
    ap.add_argument("--check", action="store_true", help="Verify all declared SVG assets and SHA-256 checksums")
    ap.add_argument("--write", action="store_true", help="Refresh sha256/bytes for explicitly declared entries")
    ap.add_argument("--render-ecosystem-summary", "--render-summary", dest="devices_json", type=Path, default=None,
                    help="Path to catalog/devices.json for data-driven summary rendering")
    ap.add_argument("--json", action="store_true", help="Emit summary as JSON")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.devices_json is not None:
            summary = build_ecosystem_summary(args.devices_json)
            print(json.dumps(summary, ensure_ascii=False, indent=2) if args.json else f"{summary['summary_en']}\n{summary['summary_zh']}")
            return 0
        if args.write:
            print(f"PAEONIA_BRAND_MANIFEST_WRITE_PASS assets={refresh_manifest(root, args.manifest)}")
            return 0
        errors, count = verify_manifest(root, args.manifest)
    except ManifestError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"PAEONIA_BRAND_MANIFEST_PASS assets={count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
