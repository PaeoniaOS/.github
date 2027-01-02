#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Shared hygiene scanner primitives: safe paths, symlink defense, .bat audit, and DCO 1.1."""

from __future__ import annotations

import os
import posixpath
import re
import subprocess
from collections.abc import Mapping
from pathlib import Path

if __package__:
    from . import hygiene_text
else:
    import hygiene_text  # type: ignore[no-redef]

EXCLUDED_DIRS = frozenset({
    ".git",
    "node_modules",
    "dist",
    "build",
    "__pycache__",
})

SECRET_KEY_EXTS = (".key", ".keys", ".pem", ".der", ".p12", ".pfx")
NON_SECRET_FORBIDDEN_EXTS = (
    ".so", ".ko", ".img", ".erofs", ".hap", ".apk", ".ta", ".bin", ".fw",
    ".wmfw", ".mbn", ".dtb", ".dtbo", ".aml", ".o", ".a", ".pyc", ".pyo",
    ".ttf", ".otf", ".sdf", ".zip", ".tar", ".gz", ".xz", ".zst", ".7z",
    ".rar", ".elf", ".exe", ".dll", ".mp4", ".mov",
)
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".ico")
ALLOWED_IMAGE_PREFIXES = ("docs/", "brand/", "assets/")
BAT_EXTS = (".bat", ".cmd")

INCUBATION_BLOB_HINT = (
    "proprietary firmware belongs in the paired *-firmware private repo, "
    "and graduating to public requires a zero-binary clean-history export"
)

# Re-export text helpers for ergonomic callers.
DOC_EXTS = hygiene_text.DOC_EXTS
SELF_GATE_FILES = hygiene_text.SELF_GATE_FILES
PRIV_KEY_BYTES_RE = hygiene_text.PRIV_KEY_BYTES_RE
check_markdown_table_columns = hygiene_text.check_markdown_table_columns
scan_common_text = hygiene_text.scan_common_text

RX_BAT_CHCP_65001 = re.compile(r'(?:^|[\s&|(@\\])"?chcp(?:\.com)?"?\s+65001\b', re.I | re.M)
RX_BAT_SET_P = re.compile(r"(?:^|[\s&|(@])set\s*/p\b", re.I)
RX_BAT_CARET = re.compile(r"\^[()&|<>%]")
RX_DCO = re.compile(
    r"^Signed-off-by:[ \t]+.+[ \t]+<[^<>\s@]+@[^<>\s@.]+(?:\.[^<>\s@.]+)+>[ \t\r]*$",
    re.MULTILINE,
)


class PathSafetyError(ValueError):
    """Raised when a repository-relative path traverses outside root or crosses a symlink."""


def ensure_safe_repo_path(root: Path, rel_path: str) -> Path:
    """Resolve rel_path under root, allowing ancestor symlinks above root but rejecting any inside root."""
    if (
        not isinstance(rel_path, str)
        or not rel_path
        or "\x00" in rel_path
        or "\\" in rel_path
        or rel_path.startswith(("/", "~"))
    ):
        raise PathSafetyError(f"Unsafe relative path: {rel_path!r}")
    real_root = Path(os.path.realpath(str(root)))
    parts = Path(rel_path).parts
    if not parts or any(part in ("", ".", "..") for part in parts):
        raise PathSafetyError(f"Path traversal component rejected: {rel_path!r}")
    cur = real_root
    for part in parts:
        cur = cur / part
        if cur.is_symlink():
            raise PathSafetyError(f"Symlink hop rejected inside repository: {rel_path!r}")
    resolved = Path(os.path.realpath(str(cur)))
    try:
        resolved.relative_to(real_root)
    except ValueError as exc:
        raise PathSafetyError(f"Resolved path escapes repository root: {rel_path!r}") from exc
    return cur


def _add_parent_dirs(rel: str, dir_set: set[str]) -> None:
    parts = rel.split("/")
    for idx in range(1, len(parts)):
        dir_set.add("/".join(parts[:idx]))


def collect_repo_entries(
    root: Path,
    *,
    tracked_only: bool = False,
) -> tuple[list[str], dict[str, str], set[str], set[str]]:
    """Collect relative file paths, symlink map, file set, and directory set for scanning."""
    if tracked_only and (root / ".git").exists():
        return _collect_tracked_entries(root)
    return _collect_walk_entries(root)


def _collect_tracked_entries(root: Path) -> tuple[list[str], dict[str, str], set[str], set[str]]:
    raw_list = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
    files: list[str] = []
    smap: dict[str, str] = {}
    file_set: set[str] = set()
    dir_set: set[str] = {"."}
    for raw_item in raw_list.split(b"\x00"):
        if not raw_item:
            continue
        rel = raw_item.decode("utf-8")
        if any(seg in EXCLUDED_DIRS for seg in rel.split("/")):
            continue
        full = root / rel
        if not os.path.lexists(full):
            continue
        files.append(rel)
        file_set.add(rel)
        _add_parent_dirs(rel, dir_set)
        if os.path.islink(full):
            smap[rel] = os.readlink(full)
    return files, smap, file_set, dir_set


def _collect_walk_entries(root: Path) -> tuple[list[str], dict[str, str], set[str], set[str]]:
    files: list[str] = []
    smap: dict[str, str] = {}
    file_set: set[str] = set()
    dir_set: set[str] = {"."}
    root_str = str(root)
    for dp, dn, fn in os.walk(root_str):
        dn[:] = sorted(d for d in dn if d not in EXCLUDED_DIRS)
        for dname in list(dn):
            dfull = os.path.join(dp, dname)
            drel = os.path.relpath(dfull, root_str).replace("\\", "/")
            if os.path.islink(dfull):
                smap[drel] = os.readlink(dfull)
                files.append(drel)
                file_set.add(drel)
                _add_parent_dirs(drel, dir_set)
                dn.remove(dname)
            else:
                dir_set.add(drel)
                _add_parent_dirs(drel, dir_set)
        for name in sorted(fn):
            full = os.path.join(dp, name)
            rel = os.path.relpath(full, root_str).replace("\\", "/")
            files.append(rel)
            file_set.add(rel)
            _add_parent_dirs(rel, dir_set)
            if os.path.islink(full):
                smap[rel] = os.readlink(full)
    return files, smap, file_set, dir_set


def _has_segment_escape(real_root_str: str, norm_rel: str) -> bool:
    cur = real_root_str
    for seg in norm_rel.split("/"):
        if not seg or seg == ".":
            continue
        cur = os.path.join(cur, seg)
        if os.path.islink(cur):
            hop_real = os.path.realpath(cur)
            if not (hop_real == real_root_str or hop_real.startswith(real_root_str + os.sep)):
                return True
    return False


def validate_symlink(
    root: Path,
    real_root_str: str,
    rel: str,
    target: str,
    file_set: set[str],
    dir_set: set[str],
    smap: dict[str, str],
    *,
    require_tracked: bool = False,
) -> str | None:
    """Validate symlink stays within real_root, resolves without cycles, and does not break."""
    cur_rel = rel
    cur_tgt = target.strip("\r\n")
    if not cur_tgt:
        return f"symlink_escape:{rel}->empty"
    visited = {rel}
    for _ in range(16):
        if cur_tgt.startswith(("/", "~")):
            return f"symlink_escape:{rel}->{cur_tgt}"
        norm = posixpath.normpath(posixpath.join(posixpath.dirname(cur_rel), cur_tgt))
        if norm in ("..", ".") or norm.startswith("../") or rel.startswith(norm + "/"):
            return f"symlink_escape:{rel}->{cur_tgt}"
        if _has_segment_escape(real_root_str, norm):
            return f"symlink_escape:{rel}->{cur_tgt}"
        resolved = os.path.normpath(os.path.join(str(root), norm))
        if require_tracked and norm not in file_set and norm not in dir_set:
            return f"broken_symlink:{rel}->{cur_tgt}"
        if not os.path.exists(resolved):
            return f"broken_symlink:{rel}->{cur_tgt}"
        real_resolved = os.path.realpath(resolved)
        if not (real_resolved == real_root_str or real_resolved.startswith(real_root_str + os.sep)):
            return f"symlink_escape:{rel}->{cur_tgt}"
        if norm in smap:
            if norm in visited:
                return f"symlink_escape:{rel}->cycle:{norm}"
            visited.add(norm)
            cur_rel = norm
            cur_tgt = smap[norm].strip("\r\n")
            continue
        return None
    return f"symlink_escape:{rel}->max_hops"


def detect_symlink_dir_cycles(smap: dict[str, str]) -> list[str]:
    """Detect directory traversal cycles introduced by relative symlinks."""
    if not smap:
        return []
    adj: dict[str, set[str]] = {}

    def add_ancestors(node: str) -> None:
        cur = node
        while cur and cur != ".":
            parent = posixpath.dirname(cur) or "."
            adj.setdefault(parent, set()).add(cur)
            if parent == ".":
                return
            cur = parent

    for rel, raw_tgt in smap.items():
        clean_t = raw_tgt.strip("\r\n")
        if not clean_t or clean_t.startswith(("/", "~")):
            continue
        norm = posixpath.normpath(posixpath.join(posixpath.dirname(rel), clean_t))
        if norm == ".." or norm.startswith("../"):
            continue
        add_ancestors(rel)
        adj.setdefault(rel, set()).add(norm)
        if norm != ".":
            add_ancestors(norm)

    color: dict[str, int] = {}
    cycles: list[str] = []

    def dfs(u: str) -> None:
        color[u] = 1
        for v in sorted(adj.get(u, ())):
            state = color.get(v, 0)
            if state == 1:
                cycles.append(f"symlink_dir_cycle:{u}->{v}")
            elif state == 0:
                dfs(v)
        color[u] = 2

    for node in sorted(adj):
        if color.get(node, 0) == 0:
            dfs(node)
    return cycles


def audit_bat_file(rel: str, raw: bytes) -> list[str]:
    """Enforce strict 7-bit ASCII, CRLF, no BOM, no chcp 65001, and no quoted set /p caret."""
    errs: list[str] = []
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append(f"bat_utf8_bom:{rel}")
    if any(b > 0x7F for b in raw):
        errs.append(f"bat_non_ascii:{rel}")
    idx = 0
    n = len(raw)
    while idx < n:
        ch = raw[idx]
        if ch == 0x0D:
            if idx + 1 < n and raw[idx + 1] == 0x0A:
                idx += 2
                continue
            errs.append(f"bat_non_crlf:{rel}")
            break
        if ch == 0x0A:
            errs.append(f"bat_non_crlf:{rel}")
            break
        idx += 1
    txt = raw.decode("ascii", errors="ignore")
    if RX_BAT_CHCP_65001.search(txt):
        errs.append(f"bat_chcp_65001:{rel}")
    for ln in txt.splitlines():
        if not RX_BAT_SET_P.search(ln):
            continue
        if any(RX_BAT_CARET.search(q) for q in re.findall(r'"([^"]*)"', ln)):
            errs.append(f"bat_set_p_caret:{rel}")
            break
    return errs


def _git_ok(root: Path, *args: str) -> bool:
    return (
        subprocess.call(
            ["git", "-C", str(root), *args],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        == 0
    )


def _resolve_dco_rev_range(root: Path, env: Mapping[str, str]) -> str | None:
    event_name = env.get("EVENT_NAME", "").strip()
    base_ref = env.get("GITHUB_BASE_REF", "").strip()
    pr_base = env.get("PR_BASE_SHA", "").strip()
    pr_head = env.get("PR_HEAD_SHA", "").strip()
    push_before = env.get("PUSH_BEFORE", "").strip()
    if event_name == "pull_request":
        if pr_base and _git_ok(root, "cat-file", "-e", f"{pr_base}^{{commit}}"):
            if pr_head and _git_ok(root, "cat-file", "-e", f"{pr_head}^{{commit}}"):
                return f"{pr_base}..{pr_head}"
            return f"{pr_base}..HEAD"
        if base_ref and _git_ok(root, "rev-parse", "--verify", "-q", f"origin/{base_ref}"):
            return f"origin/{base_ref}..HEAD"
        return None
    if event_name == "push":
        if push_before and push_before != "0" * 40 and _git_ok(root, "cat-file", "-e", f"{push_before}^{{commit}}"):
            return f"{push_before}..HEAD"
        return None
    if event_name != "workflow_dispatch" and base_ref and _git_ok(root, "rev-parse", "--verify", "-q", f"origin/{base_ref}"):
        return f"origin/{base_ref}..HEAD"
    return None


def select_dco_revs(
    root: Path,
    *,
    all_commits: bool = False,
    default_depth: int = 1,
    env: Mapping[str, str] | None = None,
) -> list[str]:
    """Select non-merge git commit SHAs to audit for DCO 1.1 sign-off."""
    if not (root / ".git").exists():
        return []
    if all_commits:
        out = subprocess.check_output(["git", "-C", str(root), "rev-list", "--no-merges", "--all"], text=True)
        return [r.strip() for r in out.splitlines() if r.strip()]
    rev_range = _resolve_dco_rev_range(root, env if env is not None else os.environ)
    if rev_range:
        out = subprocess.check_output(["git", "-C", str(root), "rev-list", "--no-merges", rev_range], text=True)
        return [r.strip() for r in out.splitlines() if r.strip()]
    cmd = ["git", "-C", str(root), "rev-list", "--no-merges", "-n", str(max(1, default_depth)), "HEAD"]
    out = subprocess.check_output(cmd, text=True)
    return [r.strip() for r in out.splitlines() if r.strip()]


def check_dco_commits(
    root: Path,
    *,
    all_commits: bool = False,
    default_depth: int = 1,
    env: Mapping[str, str] | None = None,
) -> tuple[int, list[str]]:
    """Audit selected commits for DCO 1.1 Signed-off-by trailers."""
    revs = select_dco_revs(root, all_commits=all_commits, default_depth=default_depth, env=env)
    missing: list[str] = []
    for rev in revs:
        body = subprocess.check_output(["git", "-C", str(root), "show", "-s", "--format=%B", rev], text=True)
        if not RX_DCO.search(body):
            missing.append(f"missing_dco_signoff:{rev[:12]}")
    return len(revs), missing
