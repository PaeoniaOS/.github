#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""SPDX comment extractor, boolean license parser, font & English-doc checks."""

from __future__ import annotations

import posixpath
import re

_SPDX_TOKEN = "SPDX-License-Identifier:"
_HEADER_SPDX_RE = re.compile(r"SPDX-License-Identifier:\s*\S+")
_GPL_FAMILY_RE = re.compile(r"\b(?:L?GPL|A" + r"GPL)-(?:1|2|3)\.[0-9]", re.I)
_GPL_ATOM_RE = re.compile(r"^(?:L?GPL|A" + r"GPL)-(?:1|2|3)\.[0-9]", re.I)
_GPL2_RE = re.compile(r"^GPL-2\.0(?:$|[-+])", re.I)
_PERMISSIVE_LIC_RE = re.compile(
    r"^(?:Apache-2\.0|MIT|BSD-[23]-Clause(?:-Patent)?|ISC|CC0-1\.0|BSL-1\.0|Zlib|Unlicense|CC-BY-4\.0|OFL-1\.1)$",
    re.I,
)
_REM_LINE_RE = re.compile(r"^REM(?:\s|$)", re.IGNORECASE)

RX_SIMSUN_FILENAME = re.compile(r"simsun", re.I)
RX_SIMSUN_FONT_REF = re.compile(r"simsun\.woff", re.I)
SIMSUN_DOC_ALLOWLIST = frozenset({
    "NOTICE",
    "CREDITS.md",
    "CREDITS.zh-CN.md",
    "third_party/lvgl/README.md",
})

RX_EN_ZH_SWITCHER_LINK = re.compile(
    r"\[简体中文\]\([^)]+\.zh-CN\.md\)|^\s*text:\s*\x22简体中文\x22\s*$",
    re.M,
)
RX_CJK = re.compile(r"[\u4e00-\u9fff]")


def check_header_spdx(text: str, max_lines: int) -> bool:
    """Return True if an SPDX-License-Identifier token appears within the first max_lines lines."""
    head = "\n".join(text.splitlines()[:max_lines])
    return bool(_HEADER_SPDX_RE.search(head))


def _collect_spdx_segment(seg: str, out: list[str]) -> None:
    pos = 0
    while True:
        idx = seg.find(_SPDX_TOKEN, pos)
        if idx == -1:
            return
        expr = seg[idx + len(_SPDX_TOKEN):].split("*/", 1)[0].split("-->", 1)[0].strip()
        if expr:
            out.append(expr)
        pos = idx + len(_SPDX_TOKEN)


def _scan_spdx_line(
    ln: str,
    in_c_block: bool,
    in_html_block: bool,
    out: list[str],
) -> tuple[bool, bool]:
    stripped = ln.lstrip()
    if not in_c_block and not in_html_block:
        if stripped.startswith(_SPDX_TOKEN) or _REM_LINE_RE.match(stripped):
            _collect_spdx_segment(stripped, out)
            return False, False

    n = len(ln)
    i = 0
    quote = ""
    esc = False
    while i < n:
        if in_c_block:
            end = ln.find("*/", i)
            if end == -1:
                _collect_spdx_segment(ln[i:], out)
                return True, False
            _collect_spdx_segment(ln[i:end], out)
            in_c_block = False
            i = end + 2
            continue
        if in_html_block:
            end = ln.find("-->", i)
            if end == -1:
                _collect_spdx_segment(ln[i:], out)
                return False, True
            _collect_spdx_segment(ln[i:end], out)
            in_html_block = False
            i = end + 3
            continue

        ch = ln[i]
        if quote:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == quote:
                quote = ""
            i += 1
            continue
        if ch in ("'", '"'):
            quote = ch
            i += 1
            continue
        if ln.startswith("/*", i):
            in_c_block = True
            i += 2
            continue
        if ln.startswith("<!--", i):
            in_html_block = True
            i += 4
            continue
        if ln.startswith("//", i) or ch in ("#", ";") or ln.startswith("--", i):
            _collect_spdx_segment(ln[i:], out)
            break
        i += 1
    return in_c_block, in_html_block


def extract_spdx(text: str) -> list[str]:
    """Extract SPDX license expressions from comments while ignoring string literals."""
    last_pos = text.rfind(_SPDX_TOKEN)
    if last_pos == -1:
        return []
    nl_after = text.find("\n", last_pos)
    prefix_text = text[:nl_after + 1] if nl_after != -1 else text

    out: list[str] = []
    in_c_block = False
    in_html_block = False
    for ln in prefix_text.splitlines():
        in_c_block, in_html_block = _scan_spdx_line(ln, in_c_block, in_html_block, out)
    return out


class _SpdxExprParser:
    """Recursive-descent evaluator verifying an SPDX expression permits non-GPL use."""

    def __init__(self, tokens: list[str], allow_linux_syscall_note: bool) -> None:
        self.tokens = tokens
        self.pos = 0
        self.allow_linux_syscall_note = allow_linux_syscall_note

    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self) -> str:
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def parse_or(self) -> bool:
        ok = self.parse_and()
        while (p := self.peek()) is not None and p.upper() == "OR":
            self.consume()
            ok = self.parse_and() or ok
        return ok

    def parse_and(self) -> bool:
        ok = self.parse_atom()
        while (p := self.peek()) is not None and p.upper() == "AND":
            self.consume()
            ok = self.parse_atom() and ok
        return ok

    def parse_atom(self) -> bool:
        p = self.peek()
        if p is None:
            return False
        if p == "(":
            self.consume()
            val = self.parse_or()
            if self.peek() == ")":
                self.consume()
            return val
        lic = self.consume()
        exc = ""
        nxt = self.peek()
        if nxt is not None and nxt.upper() == "WITH":
            self.consume()
            if self.peek() is not None and self.peek() != ")":
                exc = self.consume()
        if _GPL_ATOM_RE.match(lic):
            return bool(
                self.allow_linux_syscall_note
                and _GPL2_RE.match(lic)
                and exc == "Linux-syscall-note"
            )
        return bool(_PERMISSIVE_LIC_RE.match(lic))


def is_gpl_violation(expr: str, *, allow_linux_syscall_note: bool = True) -> bool:
    """Return True if an SPDX expression requires GPL/LGPL/AGPL without exemption."""
    cleaned = expr.strip().rstrip("*/").strip()
    if not _GPL_FAMILY_RE.search(cleaned):
        return False
    tokens = re.findall(r"\(|\)|[^\s()]+", cleaned)
    parser = _SpdxExprParser(tokens, allow_linux_syscall_note)
    ok_without_gpl = parser.parse_or()
    if parser.pos < len(tokens):
        return True
    return not ok_without_gpl


def has_simsun_filename(name: str) -> bool:
    """Return True if a filename references the forbidden commercial SimSun font."""
    return bool(RX_SIMSUN_FILENAME.search(name))


def has_simsun_symlink(rel: str, name: str, smap: dict[str, str]) -> bool:
    """Follow symlink hops (up to 16) to detect SimSun font references in link names or targets."""
    if has_simsun_filename(name):
        return True
    s_cur = rel
    s_tgt = smap.get(rel, "").strip("\r\n")
    seen = {rel}
    for _ in range(16):
        if not s_tgt:
            return False
        if has_simsun_filename(posixpath.basename(s_tgt)):
            return True
        if s_tgt.startswith(("/", "~")):
            return False
        s_norm = posixpath.normpath(posixpath.join(posixpath.dirname(s_cur), s_tgt))
        if has_simsun_filename(posixpath.basename(s_norm)):
            return True
        if s_norm not in smap or s_norm in seen:
            return False
        seen.add(s_norm)
        s_cur = s_norm
        s_tgt = smap[s_norm].strip("\r\n")
    return False


def has_simsun_font_ref(
    rel: str,
    text: str,
    allowlist: frozenset[str] = SIMSUN_DOC_ALLOWLIST,
) -> bool:
    """Return True if text references simsun.woff outside the documentation allowlist."""
    if rel in allowlist:
        return False
    return bool(RX_SIMSUN_FONT_REF.search(text))


def has_cjk_in_en_md(rel: str, text: str) -> bool:
    """Return True if an English Markdown file contains CJK characters outside language links."""
    if not rel.endswith(".md"):
        return False
    if rel.endswith(".zh-CN.md") or "/zh/" in rel or rel.startswith("docs/zh/"):
        return False
    body_checked = RX_EN_ZH_SWITCHER_LINK.sub("", text)
    return bool(RX_CJK.search(body_checked))
