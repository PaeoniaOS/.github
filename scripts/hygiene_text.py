#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Shared text hygiene rules: secrets, host paths, URL regressions, and Markdown table balance."""

from __future__ import annotations

import re
from collections.abc import Callable

DOC_EXTS = (".md", ".mdx", ".txt", ".html", ".vue")

SELF_GATE_FILES = frozenset({
    "scripts/hygiene_common.py",
    "scripts/hygiene_text.py",
    "scripts/hygiene_spdx.py",
    "scripts/hygiene_profiles.py",
    "scripts/hygiene_gate.py",
    "tests/test_hygiene_gate.py",
    ".github/workflows/reusable-hygiene-gate.yml",
})

UNISU_HISTORICAL_FILES = frozenset({
    "docs/community/changelog.md",
    "docs/zh/community/changelog.md",
    "CHANGELOG.md",
    "CHANGELOG.zh-CN.md",
    "NOTICE",
})

PRIV_KEY_BYTES_RE = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]* )?PRIVATE KEY(?: BLOCK)?-----"
)
RX_PRIV_KEY = re.compile(r"-----BEGIN (?:[A-Z0-9 ]* )?PRIVATE KEY(?: BLOCK)?-----")
RX_TOKEN = re.compile(
    r"\b(?:gh[pous]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"glpat-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35})\b"
)
RX_HOST_HOME = re.compile(
    r"(?<![A-Za-z0-9_./-])/" + "home"
    + r"/(?!runner\b|ubuntu\b|user\b|debian\b|paeonia\b|paeoniaos\b|uniohos\b|builder\b|dev\b|yourname\b)[a-zA-Z0-9._-]+/"
)
RX_HOST_HOME_STRICT = re.compile(
    r"(?<![A-Za-z0-9_./-])/" + "home"
    + r"/(?!(?:runner|ubuntu|user|debian|paeonia|paeoniaos|uniohos|builder|dev|yourname)(?![A-Za-z0-9._-])|<)[A-Za-z0-9._-]+"
)
RX_MACOS_HOME = re.compile(
    r"(?<![A-Za-z0-9_./-])/Users/(?!runner\b|user\b|yourname\b|currentUser\b)[a-zA-Z0-9._-]+/"
)
RX_MACOS_HOME_STRICT = re.compile(
    r"(?<![A-Za-z0-9_./-])/Users/(?!(?:runner|user|yourname|currentUser)(?![A-Za-z0-9._-])|<)[A-Za-z0-9._-]+"
)
RX_LEGACY_DOCS = re.compile(r"paeoniaos\.github" + r"\.io/docs(?![A-Za-z0-9_-])", re.I)
RX_PRIVATE_LEAK = re.compile(
    r"dl\.ever" + r"beam\.cn|8620" + r"21495|"
    + "付费" + "买包|" + "付费" + "下载|" + "付费" + "获取|"
    + r"\b(?:paid\s+rom|paid\s+download|paid\s+firmware)\b",
    re.I,
)
_UNISU_SLUG = "Hi-Jiajun/" + "uni" + "su"
RX_ARCHIVED_UNISU_URL = re.compile(
    r"(?:https?://(?:www\.)?|//)?(?:github\.com|raw\.githubusercontent\.com|api\.github\.com/repos|"
    r"img\.shields\.io/[^\s\"'<>)]*)/" + re.escape(_UNISU_SLUG) + r"(?![A-Za-z0-9_-])|"
    r"git@github\.com:" + re.escape(_UNISU_SLUG) + r"(?![A-Za-z0-9_-])|"
    r"remains\s+`?" + re.escape(_UNISU_SLUG) + r"`?|保持\s+`?" + re.escape(_UNISU_SLUG) + r"`?",
    re.I,
)
RX_ARCHIVED_UNISU_SLUG = re.compile(
    r"(?<![A-Za-z0-9_-])" + re.escape(_UNISU_SLUG) + r"(?![A-Za-z0-9_-])",
    re.I,
)
RX_DEAD_SPONSOR_MD = re.compile(
    r"Hi-Jiajun/Hi-Jiajun/(?:(?:blob|raw|tree|blame)/)?[^\s\"'<>)]*"
    + r"SPONSOR(?:\.zh-CN)?\.md(?![A-Za-z0-9_-])",
    re.I,
)
_RESTRICTED_PRIVATE_REPO = "paeonia-" + "store"
RX_RESTRICTED_PRIVATE_MENTION = re.compile(
    r"(?<![A-Za-z0-9_-])" + re.escape(_RESTRICTED_PRIVATE_REPO) + r"(?![A-Za-z0-9_-])",
    re.I,
)
RX_PRIVATE_REPO_URL_IN_DOCS = re.compile(
    r"https?://(?:www\.)?(?:github\.com|raw\.githubusercontent\.com)/"
    r"(?:PaeoniaOS|PaeoniaOS-Devices)/"
    r"(?:(?:qualcomm-common|[A-Za-z0-9._-]+-(?:overlay|firmware|dev|private)|"
    + re.escape(_RESTRICTED_PRIVATE_REPO)
    + r")(?:\.git)?(?![A-Za-z0-9._-])"
    r"|(?:qualcomm-sm\d+|qualcomm-sdm\d+|mediatek-mt\d+|apple-a9-)"
    r"[A-Za-z0-9._-]*(?:\.git)?(?![A-Za-z0-9._-]))",
    re.I,
)
RX_MD_FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
RX_MD_TABLE_SEP = re.compile(
    r"^[ \t]*\|?[ \t]*:?-{3,}:?[ \t]*(?:\|[ \t]*:?-{3,}:?[ \t]*)+\|?[ \t]*$"
)


def _unescaped_pipe_positions(line: str) -> list[int]:
    pos: list[int] = []
    for idx, ch in enumerate(line):
        if ch != "|":
            continue
        bs = 0
        k = idx - 1
        while k >= 0 and line[k] == "\\":
            bs += 1
            k -= 1
        if bs % 2 == 0:
            pos.append(idx)
    return pos


def _count_md_table_cols(line: str) -> int:
    stripped = line.strip()
    pipes = _unescaped_pipe_positions(stripped)
    if not pipes:
        return 0
    start = 1 if pipes[0] == 0 else 0
    end = len(pipes) - 1 if pipes[-1] == len(stripped) - 1 and len(pipes) > start else len(pipes)
    return len(pipes[start:end]) + 1


def check_markdown_table_columns(rel_path: str, content: str) -> list[str]:
    """Check Markdown pipe tables outside fenced code blocks for column-count collapse."""
    issues: list[str] = []
    lines = content.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    i = 0
    total = len(lines)
    while i < total:
        ln = lines[i]
        fm = RX_MD_FENCE.match(ln)
        if fm:
            token = fm.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_len and ln.strip() == token:
                in_fence = False
            i += 1
            continue
        if in_fence or i + 1 >= total or not RX_MD_TABLE_SEP.match(lines[i + 1]) or not _unescaped_pipe_positions(ln):
            i += 1
            continue
        expected = _count_md_table_cols(lines[i + 1])
        header_cols = _count_md_table_cols(ln)
        if header_cols != expected:
            issues.append(f"md_table_col_collapse:{rel_path}:{i + 1}:expected={expected},got={header_cols}")
        j = i + 2
        while j < total:
            row = lines[j]
            if not row.strip() or RX_MD_FENCE.match(row) or not _unescaped_pipe_positions(row):
                break
            got = _count_md_table_cols(row)
            if got != expected:
                issues.append(f"md_table_col_collapse:{rel_path}:{j + 1}:expected={expected},got={got}")
            j += 1
        i = j
    return issues


def scan_common_text(
    rel: str,
    low_name: str,
    txt: str,
    *,
    add_hard: Callable[[str], None],
    add_soft: Callable[[str, str], None],
    self_gate_files: frozenset[str] = frozenset(),
    strict_host_home: bool = False,
) -> None:
    """Apply cross-repository secret, path-leak, URL regression, and Markdown table checks."""
    is_self = rel in self_gate_files
    if RX_PRIV_KEY.search(txt):
        add_hard(f"private_key_pem:{rel}")
    if not is_self and RX_TOKEN.search(txt):
        add_hard(f"secret_token:{rel}")
    rx_host = RX_HOST_HOME_STRICT if strict_host_home else RX_HOST_HOME
    rx_mac = RX_MACOS_HOME_STRICT if strict_host_home else RX_MACOS_HOME
    if not is_self and rx_host.search(txt):
        add_soft(f"host_user_home:{rel}", "sanitize personal workstation home paths before public graduation")
    if not is_self and rx_mac.search(txt):
        add_soft(f"macos_user_home:{rel}", "sanitize personal workstation home paths before public graduation")
    if is_self:
        return
    if RX_LEGACY_DOCS.search(txt):
        add_soft(f"legacy_github_io_docs_url:{rel}", "use https://paeoniaos.com/ links before public graduation")
    if RX_PRIVATE_LEAK.search(txt):
        add_hard(f"private_domain_or_paid_rom_leak:{rel}")
    if RX_ARCHIVED_UNISU_URL.search(txt):
        add_soft(f"archived_unisu_url_regression:{rel}", "")
    elif rel not in UNISU_HISTORICAL_FILES and RX_ARCHIVED_UNISU_SLUG.search(txt):
        add_soft(f"archived_unisu_slug_regression:{rel}", "")
    if RX_DEAD_SPONSOR_MD.search(txt):
        add_soft(f"dead_sponsor_md_link:{rel}", "")
    if RX_RESTRICTED_PRIVATE_MENTION.search(txt):
        add_hard(f"restricted_private_repo_leak:{rel}")
    if low_name.endswith(DOC_EXTS) and RX_PRIVATE_REPO_URL_IN_DOCS.search(txt):
        add_soft(
            f"private_repo_url_in_docs:{rel}",
            "downgrade clickable private GitHub URL to inline code before public graduation",
        )
    if low_name.endswith(".md"):
        for tbl_issue in check_markdown_table_columns(rel, txt):
            add_soft(tbl_issue, "escape literal pipe as \\| inside Markdown table cells")
