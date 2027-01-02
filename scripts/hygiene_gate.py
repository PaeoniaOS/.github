#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Unified PaeoniaOS public repository hygiene, SPDX, visibility-fuse, and DCO 1.1 gate."""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

if __package__:
    from . import hygiene_common, hygiene_profiles, hygiene_spdx
else:
    import hygiene_common  # type: ignore[no-redef]
    import hygiene_profiles  # type: ignore[no-redef]
    import hygiene_spdx  # type: ignore[no-redef]


def _scan_single_file(
    spec: hygiene_profiles.ProfileSpec,
    root: Path,
    rel: str,
    errs: list[str],
    warns: list[str],
    *,
    incubation_mode: bool,
) -> bool:
    """Scan one regular repository file; return True if counted as checked."""
    full = root / rel
    if not full.is_file():
        return False
    name = full.name
    low = name.lower()

    def add_hard(code: str) -> None:
        errs.append(code)

    def add_soft(code: str, hint: str = "") -> None:
        if incubation_mode:
            warns.append(f"{code} ({hint})" if hint else code)
        else:
            errs.append(code)

    if spec.forbid_simsun_fonts and hygiene_spdx.has_simsun_filename(name):
        add_hard(f"forbidden_commercial_font_file:{rel}")
        return False
    if low.endswith(hygiene_common.SECRET_KEY_EXTS):
        add_hard(f"forbidden_binary_ext:{rel}")
        return False
    if low.endswith(hygiene_common.NON_SECRET_FORBIDDEN_EXTS) or ".so." in low:
        raw_ext = full.read_bytes()
        if hygiene_common.PRIV_KEY_BYTES_RE.search(raw_ext):
            add_hard(f"private_key_pem:{rel}")
        else:
            add_soft(f"forbidden_binary_ext:{rel}", hygiene_common.INCUBATION_BLOB_HINT)
        return False
    if low.endswith(hygiene_common.IMAGE_EXTS):
        if spec.allow_doc_images and rel.startswith(hygiene_common.ALLOWED_IMAGE_PREFIXES):
            return True
        if not spec.allow_doc_images:
            add_hard(f"forbidden_image:{rel}")
        else:
            add_soft(
                f"disallowed_image_location:{rel}",
                "move documentation images under docs/, brand/, or assets/ before public release",
            )
        return False

    raw = full.read_bytes()
    if b"\x00" in raw:
        if hygiene_common.PRIV_KEY_BYTES_RE.search(raw):
            add_hard(f"private_key_pem:{rel}")
        else:
            add_soft(f"binary_nul_blob:{rel}", hygiene_common.INCUBATION_BLOB_HINT)
        return False
    if low.endswith(hygiene_common.BAT_EXTS):
        for bat_err in hygiene_common.audit_bat_file(rel, raw):
            add_hard(bat_err)
    try:
        txt = raw.decode("utf-8")
    except UnicodeDecodeError:
        add_hard(f"non_utf8_file:{rel}")
        return False

    hygiene_common.scan_common_text(
        rel,
        low,
        txt,
        add_hard=add_hard,
        add_soft=add_soft,
        self_gate_files=hygiene_common.SELF_GATE_FILES if spec.name == "org" else frozenset(),
        strict_host_home=spec.strict_host_home,
    )
    hygiene_profiles.run_profile_text_checks(spec, rel, low, txt, errs)
    return True


def _make_report(
    *,
    ok: bool,
    profile: str,
    profile_source: str,
    root: Path,
    checked_files: int = 0,
    checked_commits: int = 0,
    incubation_mode: bool = False,
    visibility_fuse: list[str] | None = None,
    warnings: list[str] | None = None,
    failures: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "ok": ok,
        "profile": profile,
        "profile_source": profile_source,
        "root": str(root),
        "checked_files": checked_files,
        "checked_commits": checked_commits,
        "incubation_mode": incubation_mode,
        "visibility_fuse": visibility_fuse or [],
        "warnings": warnings or [],
        "failures": failures or [],
    }


def _scan_repo_tree(
    spec: hygiene_profiles.ProfileSpec,
    root: Path,
    errs: list[str],
    warns: list[str],
    *,
    incubation_mode: bool,
    use_tracked: bool,
) -> int:
    files, smap, file_set, dir_set = hygiene_common.collect_repo_entries(root, tracked_only=use_tracked)
    real_root_str = os.path.realpath(str(root))
    errs.extend(hygiene_common.detect_symlink_dir_cycles(smap))
    require_tracked = use_tracked and (root / ".git").exists()

    checked_files = 0
    for rel in files:
        if rel in smap:
            if spec.forbid_simsun_fonts and hygiene_spdx.has_simsun_symlink(rel, Path(rel).name, smap):
                errs.append(f"forbidden_commercial_font_file:{rel}")
                continue
            sym_err = hygiene_common.validate_symlink(
                root,
                real_root_str,
                rel,
                smap[rel],
                file_set,
                dir_set,
                smap,
                require_tracked=require_tracked,
            )
            if sym_err:
                errs.append(sym_err)
            continue
        if _scan_single_file(spec, root, rel, errs, warns, incubation_mode=incubation_mode):
            checked_files += 1
    return checked_files


def run_gate(
    root: Path,
    *,
    profile: str = "auto",
    config_path: Path | None = None,
    incubation_mode: bool = False,
    visibility_fuse: bool = False,
    repo_name: str = "",
    repo_full_name: str = "",
    repo_private: str = "",
    check_dco: bool = True,
    all_commits: bool = False,
    tracked_only: bool | None = None,
    env: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Execute the unified hygiene gate and return a structured report."""
    errs: list[str] = []
    warns: list[str] = []
    fuse_lines: list[str] = []

    if visibility_fuse:
        fuse_rc, fuse_lines = hygiene_profiles.evaluate_visibility_fuse(
            repo_name=repo_name,
            repo_full_name=repo_full_name,
            repo_private=repo_private,
            incubation_mode="true" if incubation_mode else "false",
        )
        if fuse_rc != 0:
            return _make_report(
                ok=False,
                profile=profile,
                profile_source="visibility_fuse",
                root=root,
                incubation_mode=incubation_mode,
                visibility_fuse=fuse_lines,
                warnings=warns,
                failures=fuse_lines,
            )

    if not root.is_dir():
        return _make_report(
            ok=False,
            profile=profile,
            profile_source="error",
            root=root,
            incubation_mode=incubation_mode,
            visibility_fuse=fuse_lines,
            warnings=warns,
            failures=errs + [f"root_not_directory:{root}"],
        )

    try:
        spec, profile_source = hygiene_profiles.detect_profile(
            root,
            requested=profile,
            config_path=config_path,
            repo_name=repo_name,
            repo_full_name=repo_full_name,
        )
    except hygiene_profiles.ConfigError as exc:
        return _make_report(
            ok=False,
            profile=profile,
            profile_source="config_error",
            root=root,
            incubation_mode=incubation_mode,
            visibility_fuse=fuse_lines,
            warnings=warns,
            failures=errs + [f"config_error:{exc}"],
        )

    hygiene_profiles.run_profile_prechecks(spec, root, errs)
    use_tracked = spec.tracked_only_if_git if tracked_only is None else tracked_only
    checked_files = _scan_repo_tree(
        spec,
        root,
        errs,
        warns,
        incubation_mode=incubation_mode,
        use_tracked=use_tracked,
    )

    checked_commits = 0
    if check_dco and (root / ".git").exists():
        checked_commits, missing_dco = hygiene_common.check_dco_commits(
            root,
            all_commits=all_commits,
            default_depth=spec.default_dco_depth,
            env=env,
        )
        for item in missing_dco:
            if incubation_mode:
                warns.append(f"{item} (sign commits with git commit -s before public graduation)")
            else:
                errs.append(item)

    return _make_report(
        ok=len(errs) == 0,
        profile=spec.name,
        profile_source=profile_source,
        root=root,
        checked_files=checked_files,
        checked_commits=checked_commits,
        incubation_mode=incubation_mode,
        visibility_fuse=fuse_lines,
        warnings=warns,
        failures=errs,
    )


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="PaeoniaOS unified public repository hygiene & DCO 1.1 gate")
    ap.add_argument("--root", default=".", help="Repository root directory to scan")
    ap.add_argument(
        "--profile",
        default="auto",
        choices=("auto", *hygiene_profiles.VALID_PROFILES),
        help="Hygiene rule profile (default: auto)",
    )
    ap.add_argument("--config", type=Path, default=None, help="Explicit path to .paeonia-hygiene.json")
    ap.add_argument(
        "--incubation-mode",
        action="store_true",
        default=False,
        help="Relax non-secret hygiene checks to warnings (private incubation repos only)",
    )
    ap.add_argument("--visibility-fuse", action="store_true", help="Run Private-Only Visibility & Incubation Fuse")
    ap.add_argument("--repo-name", default=os.environ.get("REPO_NAME", ""), help="Repository short name")
    ap.add_argument("--repo-full-name", default=os.environ.get("REPO_FULL_NAME", ""), help="Repository owner/name")
    ap.add_argument("--repo-private", default=os.environ.get("REPO_PRIVATE", ""), help="Repository private flag (true/false)")
    ap.add_argument("--no-dco", action="store_true", help="Skip Git DCO 1.1 commit sign-off check")
    ap.add_argument("--all-commits", action="store_true", help="Check DCO 1.1 across full Git history")
    ap.add_argument("--tracked-only", action="store_true", default=None, help="Scan git ls-files tracked paths only")
    ap.add_argument("--json", action="store_true", help="Emit structured JSON report")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    inc_env = os.environ.get("INCUBATION_MODE", "false").strip().lower() == "true"
    incubation = bool(args.incubation_mode or inc_env)
    report = run_gate(
        Path(os.path.abspath(args.root)),
        profile=args.profile,
        config_path=args.config,
        incubation_mode=incubation,
        visibility_fuse=args.visibility_fuse,
        repo_name=args.repo_name,
        repo_full_name=args.repo_full_name,
        repo_private=args.repo_private,
        check_dco=not args.no_dco,
        all_commits=args.all_commits,
        tracked_only=args.tracked_only,
    )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 1

    for w in report["warnings"][:40]:
        print(f"::warning::[incubation_mode] {w}")
    if len(report["warnings"]) > 40:
        print(f"::warning::[incubation_mode] ... and {len(report['warnings']) - 40} more warnings")

    if not report["ok"]:
        for item in report["failures"][:40]:
            print(f"FAIL: {item}", file=sys.stderr)
        if len(report["failures"]) > 40:
            print(f"FAIL: ... and {len(report['failures']) - 40} more failures", file=sys.stderr)
        return 1

    mode_str = "incubation" if report["incubation_mode"] else "strict"
    print(
        f"PAEONIA_HYGIENE_GATE=PASS (profile={report['profile']}, mode={mode_str}, "
        f"checked_files={report['checked_files']}, checked_commits={report['checked_commits']}, "
        f"warnings={len(report['warnings'])})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
