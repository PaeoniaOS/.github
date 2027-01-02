#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Repository hygiene profiles, visibility fuse, and .paeonia-hygiene.json loader."""

from __future__ import annotations

import json
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path
from typing import Any

if __package__:
    from . import hygiene_common, hygiene_spdx
else:
    import hygiene_common  # type: ignore[no-redef]
    import hygiene_spdx  # type: ignore[no-redef]

VALID_PROFILES = ("default", "docs", "core", "recovery", "plugin", "org")
PRIVATE_SUFFIX_RE = re.compile(r"(?:-firmware|-dev|-private)$", re.IGNORECASE)
RX_DEAD_UNIODECK = re.compile(r"github\.com/PaeoniaOS/uniodeck|/tools/uniodeck", re.I)
RX_STALE_SO_NAME = re.compile(r"libdijun_cb1_(?:dyn_hdr|dovi)\.so")

PLUGIN_REQUIRED_TOP_FILES = (
    "LICENSE",
    "NOTICE",
    "README.md",
    "README.zh-CN.md",
    "Makefile",
    "LICENSES/Apache-2.0.txt",
    "LICENSES/GPL-2.0-or-later.txt",
    "LICENSES/LGPL-2.1-or-later.txt",
)


class ConfigError(ValueError):
    """Raised when .paeonia-hygiene.json is a symlink, malformed, or violates schema."""


@dataclass(frozen=True)
class ProfileSpec:
    name: str
    allow_doc_images: bool = True
    forbid_gpl_spdx: bool = False
    allow_linux_syscall_note: bool = True
    forbid_simsun_fonts: bool = False
    check_cjk_in_en_md: bool = False
    check_dead_uniodeck: bool = False
    tracked_only_if_git: bool = False
    strict_host_home: bool = False
    default_dco_depth: int = 1


PROFILES: dict[str, ProfileSpec] = {
    "default": ProfileSpec(name="default"),
    "docs": ProfileSpec(name="docs", check_dead_uniodeck=True),
    "core": ProfileSpec(name="core", check_dead_uniodeck=True),
    "recovery": ProfileSpec(
        name="recovery",
        allow_doc_images=False,
        forbid_gpl_spdx=True,
        allow_linux_syscall_note=True,
        forbid_simsun_fonts=True,
        check_cjk_in_en_md=True,
        tracked_only_if_git=True,
        strict_host_home=True,
        default_dco_depth=20,
    ),
    "plugin": ProfileSpec(
        name="plugin",
        tracked_only_if_git=True,
        default_dco_depth=20,
    ),
    "org": ProfileSpec(name="org"),
}


def evaluate_visibility_fuse(
    repo_name: str,
    repo_full_name: str,
    repo_private: str,
    incubation_mode: str,
) -> tuple[int, list[str]]:
    """Enforce permanent-private repository suffix and incubation_mode visibility guardrails."""
    full_name = (repo_full_name or "").strip()
    name = (repo_name or "").strip()
    if not name and "/" in full_name:
        name = full_name.rsplit("/", 1)[1]
    repo_label = full_name or name or "<unknown-repo>"

    is_private = (repo_private or "").strip().lower() == "true"
    is_incubation = (incubation_mode or "false").strip().lower() == "true"

    errors: list[str] = []
    if not is_private:
        if PRIVATE_SUFFIX_RE.search(name):
            errors.append(
                f"::error::[VISIBILITY FUSE] {repo_label} carries a permanent-private suffix "
                "(-firmware/-dev/-private) but is PUBLIC! "
                "Switch repository visibility back to Private immediately."
            )
        if is_incubation:
            errors.append(
                f"::error::[VISIBILITY FUSE] {repo_label} has incubation_mode=true while PUBLIC! "
                "Public repositories must disable incubation_mode or remain Private."
            )
    if errors:
        return 1, errors
    visibility = "private" if is_private else "public"
    inc_str = "true" if is_incubation else "false"
    return 0, [
        f"VISIBILITY_FUSE_PASS (repo={repo_label}, visibility={visibility}, incubation_mode={inc_str})"
    ]


def _reject_config_symlink(root: Path, cfg_path: Path, *, inside_root: bool) -> Path:
    if inside_root:
        rel = os.path.relpath(str(cfg_path), str(root)).replace("\\", "/")
        try:
            return hygiene_common.ensure_safe_repo_path(root, rel)
        except hygiene_common.PathSafetyError as exc:
            raise ConfigError(f"Unsafe hygiene config path: {exc}") from exc
    if os.path.islink(cfg_path):
        raise ConfigError(f"Symlink hygiene config rejected: {cfg_path}")
    return cfg_path


def load_hygiene_config(root: Path, config_path: Path | None = None) -> dict[str, Any] | None:
    """Load and validate .paeonia-hygiene.json, rejecting symlinks and malformed JSON."""
    inside_root = config_path is None
    cfg_path = (root / ".paeonia-hygiene.json") if config_path is None else config_path
    if not os.path.lexists(cfg_path):
        if config_path is not None:
            raise ConfigError(f"Hygiene config file not found: {cfg_path}")
        return None
    safe_path = _reject_config_symlink(root, cfg_path, inside_root=inside_root)
    if not safe_path.is_file():
        raise ConfigError(f"Hygiene config is not a regular file: {safe_path}")
    try:
        data = json.loads(safe_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ConfigError(f"Invalid hygiene config JSON ({safe_path}): {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError("Hygiene config must be a JSON object")
    if data.get("schema_version") != 1:
        raise ConfigError(f"Unsupported hygiene config schema_version: {data.get('schema_version')!r}")
    profile = data.get("profile")
    if not isinstance(profile, str) or profile not in VALID_PROFILES:
        raise ConfigError(f"Invalid hygiene config profile: {profile!r}")
    return data


def detect_profile(
    root: Path,
    requested: str = "auto",
    config_path: Path | None = None,
    repo_name: str = "",
    repo_full_name: str = "",
) -> tuple[ProfileSpec, str]:
    """Resolve effective ProfileSpec from explicit flag, .paeonia-hygiene.json, or heuristics."""
    cfg = load_hygiene_config(root, config_path=config_path)
    if requested != "auto":
        if requested not in PROFILES:
            raise ConfigError(f"Unknown hygiene profile: {requested!r}")
        return PROFILES[requested], "explicit"
    if cfg is not None:
        return PROFILES[cfg["profile"]], "config"

    rname = repo_name.strip().lower()
    if not rname and "/" in repo_full_name:
        rname = repo_full_name.rsplit("/", 1)[1].strip().lower()
    if not rname:
        rname = root.name.strip().lower()
    if (root / "registry" / "plugins.json").is_file() or rname == "plugin":
        return PROFILES["plugin"], "inferred"
    if (root / "docs" / "public" / "CNAME").is_file() or (root / "docs" / ".vitepress" / "config.mts").is_file() or rname == "docs":
        return PROFILES["docs"], "inferred"
    if (
        rname == ".github"
        or (root / ".github" / "workflows" / "reusable-hygiene-gate.yml").is_file()
        or (root / "TEAM-GOVERNANCE.md").is_file()
    ):
        return PROFILES["org"], "inferred"
    if rname == "recovery":
        return PROFILES["recovery"], "inferred"
    if rname == "core":
        return PROFILES["core"], "inferred"
    return PROFILES["default"], "default"


def _check_docs_cname_and_robots(root: Path, errs: list[str]) -> None:
    try:
        cname = hygiene_common.ensure_safe_repo_path(root, "docs/public/CNAME")
    except hygiene_common.PathSafetyError:
        errs.append("bad_docs_cname_type:docs/public/CNAME")
        cname = None
    if cname is not None:
        if not os.path.lexists(cname):
            errs.append("missing_docs_cname:docs/public/CNAME")
        elif os.path.islink(cname) or not os.path.isfile(cname) or not stat.S_ISREG(os.lstat(cname).st_mode):
            errs.append("bad_docs_cname_type:docs/public/CNAME")
        elif cname.read_bytes() != b"paeoniaos.com\n":
            errs.append("bad_docs_cname_content:docs/public/CNAME")

    try:
        robots = hygiene_common.ensure_safe_repo_path(root, "docs/public/robots.txt")
    except hygiene_common.PathSafetyError:
        errs.append("bad_docs_robots_type:docs/public/robots.txt")
        return
    if not os.path.lexists(robots):
        errs.append("missing_docs_robots:docs/public/robots.txt")
        return
    if os.path.islink(robots) or not os.path.isfile(robots) or not stat.S_ISREG(os.lstat(robots).st_mode):
        errs.append("bad_docs_robots_type:docs/public/robots.txt")
        return
    txt = robots.read_text(encoding="utf-8", errors="replace")
    dirs = [ln for ln in (line.split("#", 1)[0].strip() for line in txt.splitlines()) if ln]
    kv = [(d.partition(":")[0].strip().lower(), d.partition(":")[2].strip()) for d in dirs if ":" in d]
    if any(k == "disallow" for k, _ in kv):
        errs.append("bad_docs_robots_disallow:docs/public/robots.txt")
    if not any(k == "sitemap" and v == "https://paeoniaos.com/sitemap.xml" for k, v in kv):
        errs.append("bad_docs_robots_sitemap:docs/public/robots.txt")
    if (
        len(kv) != len(dirs)
        or not any(k == "user-agent" and v == "*" for k, v in kv)
        or not any(k == "allow" and v == "/" for k, v in kv)
    ):
        errs.append("bad_docs_robots_directives:docs/public/robots.txt")


def _check_core_root_notice(root: Path, errs: list[str]) -> None:
    notice = root / "NOTICE"
    if not os.path.lexists(notice) or os.path.islink(notice) or not notice.is_file():
        errs.append("missing_root_notice:NOTICE")
        return
    if notice.stat().st_size == 0:
        errs.append("missing_root_notice:NOTICE")


def _check_plugin_entry(root: Path, entry: Any, errs: list[str]) -> None:
    if not isinstance(entry, dict):
        errs.append("invalid_plugin_registry_entry")
        return
    if entry.get("external_repo"):
        return
    pid = str(entry.get("id", "<unknown>"))
    rel_dir = entry.get("path", "")
    try:
        pdir = hygiene_common.ensure_safe_repo_path(root, rel_dir)
    except hygiene_common.PathSafetyError:
        errs.append(f"invalid_plugin_path:{pid}:{rel_dir}")
        return
    pjson = pdir / "plugin.json"
    plic = pdir / "LICENSE"
    if os.path.islink(pjson) or not pjson.is_file() or os.path.islink(plic) or not plic.is_file():
        errs.append(f"plugin_missing_metadata:{pid}")
        return
    try:
        meta = json.loads(pjson.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        errs.append(f"plugin_invalid_json:{pid}")
        return
    if not isinstance(meta, dict):
        errs.append(f"plugin_invalid_json:{pid}")
        return
    entry_lic = entry.get("license")
    meta_lic = meta.get("license")
    if (
        not isinstance(entry_lic, str)
        or not entry_lic.strip()
        or not isinstance(meta_lic, str)
        or not meta_lic.strip()
        or meta_lic.strip() != entry_lic.strip()
    ):
        errs.append(f"plugin_license_mismatch:{pid}")
    soname = meta.get("soname")
    outputs = entry.get("outputs", [])
    if soname and (not isinstance(outputs, list) or soname not in outputs):
        errs.append(f"plugin_soname_missing_in_outputs:{pid}:{soname}")
    sinks = meta.get("sinks", {})
    if isinstance(sinks, dict):
        for sname, scfg in sinks.items():
            tip = scfg.get("target_install_path", "") if isinstance(scfg, dict) else ""
            if soname and tip and not tip.endswith("/" + soname):
                errs.append(f"plugin_sink_target_mismatch:{pid}:{sname}")


def _check_plugin_repo(root: Path, errs: list[str]) -> None:
    try:
        reg_path = hygiene_common.ensure_safe_repo_path(root, "registry/plugins.json")
    except hygiene_common.PathSafetyError:
        errs.append("invalid_plugin_registry_path:registry/plugins.json")
        return
    if not reg_path.is_file():
        errs.append("missing_plugin_registry:registry/plugins.json")
    else:
        try:
            reg = json.loads(reg_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            errs.append("invalid_plugin_registry_json:registry/plugins.json")
            reg = None
        if isinstance(reg, dict) and isinstance(reg.get("plugins"), list):
            for entry in reg["plugins"]:
                _check_plugin_entry(root, entry, errs)
        elif reg is not None:
            errs.append("invalid_plugin_registry_schema:registry/plugins.json")

    for rf in PLUGIN_REQUIRED_TOP_FILES:
        try:
            fpath = hygiene_common.ensure_safe_repo_path(root, rf)
        except hygiene_common.PathSafetyError:
            errs.append(f"missing_required_top_file:{rf}")
            continue
        if not os.path.lexists(fpath) or os.path.islink(fpath) or not fpath.is_file():
            errs.append(f"missing_required_top_file:{rf}")


def _check_org_repo(root: Path, errs: list[str]) -> None:
    try:
        manifest = hygiene_common.ensure_safe_repo_path(root, "brand/manifest.json")
    except hygiene_common.PathSafetyError:
        errs.append("invalid_brand_manifest_type:brand/manifest.json")
        return
    if not os.path.lexists(manifest):
        return
    if os.path.islink(manifest) or not manifest.is_file():
        errs.append("invalid_brand_manifest_type:brand/manifest.json")
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        errs.append("invalid_brand_manifest_json:brand/manifest.json")
        return
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        errs.append("invalid_brand_manifest_schema:brand/manifest.json")


def run_profile_prechecks(spec: ProfileSpec, root: Path, errs: list[str]) -> None:
    """Execute repository-level prechecks specific to the active profile."""
    if spec.name == "docs":
        _check_docs_cname_and_robots(root, errs)
    elif spec.name == "core":
        _check_core_root_notice(root, errs)
    elif spec.name == "plugin":
        _check_plugin_repo(root, errs)
    elif spec.name == "org":
        _check_org_repo(root, errs)


def run_profile_text_checks(
    spec: ProfileSpec,
    rel: str,
    low_name: str,
    txt: str,
    errs: list[str],
) -> None:
    """Execute per-file text rules specific to the active profile."""
    is_self = spec.name == "org" and rel in hygiene_common.SELF_GATE_FILES
    if spec.name == "docs" and low_name.endswith(".vue"):
        if not hygiene_spdx.check_header_spdx(txt, 5):
            errs.append(f"missing_vue_spdx:{rel}")
    if spec.name == "core" and low_name.endswith(".java"):
        if not hygiene_spdx.check_header_spdx(txt, 10):
            errs.append(f"missing_java_spdx:{rel}")
    if spec.check_dead_uniodeck and not is_self and RX_DEAD_UNIODECK.search(txt):
        errs.append(f"dead_uniodeck_link:{rel}")
    if spec.forbid_simsun_fonts and not is_self and hygiene_spdx.has_simsun_font_ref(rel, txt):
        errs.append(f"forbidden_commercial_font_ref:{rel}")
    if spec.forbid_gpl_spdx and not is_self:
        if any(
            hygiene_spdx.is_gpl_violation(e, allow_linux_syscall_note=spec.allow_linux_syscall_note)
            for e in hygiene_spdx.extract_spdx(txt)
        ):
            errs.append(f"gpl_in_permissive:{rel}")
    if spec.check_cjk_in_en_md and hygiene_spdx.has_cjk_in_en_md(rel, txt):
        errs.append(f"cjk_in_en_md:{rel}")
    if spec.name == "plugin":
        if not is_self and RX_STALE_SO_NAME.search(txt):
            errs.append(f"stale_so_name:{rel}")
        if low_name.endswith((".c", ".h")):
            if not hygiene_spdx.check_header_spdx(txt, 8):
                errs.append(f"missing_c_spdx:{rel}")
            head = "\n".join(txt.splitlines()[:8])
            if "plugins/cb1-hdr/" in rel and "gpl-3.0" in head.lower():
                errs.append(f"disallowed_gpl3_in_cb1_hdr:{rel}")
