#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Comprehensive unit tests for PaeoniaOS unified hygiene gate, profiles, SPDX, and visibility fuse."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import hygiene_common, hygiene_gate, hygiene_profiles, hygiene_spdx

REPO_ROOT = Path(__file__).resolve().parents[1]


def _write(path: Path, data: str | bytes) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, bytes):
        path.write_bytes(data)
    else:
        path.write_text(data, encoding="utf-8")
    return path


def _git_init_and_commit(root: Path, msg: str, rel_file: str = "README.md", body: str = "# Demo\n") -> str:
    _write(root / rel_file, body)
    subprocess.check_call(["git", "-C", str(root), "init", "-q"])
    subprocess.check_call(["git", "-C", str(root), "config", "user.name", "Test Bot"])
    subprocess.check_call(["git", "-C", str(root), "config", "user.email", "bot@example.com"])
    subprocess.check_call(["git", "-C", str(root), "add", rel_file])
    subprocess.check_call(["git", "-C", str(root), "commit", "-q", "-m", msg])
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()


def _make_valid_plugin_repo(root: Path) -> None:
    _write(root / ".paeonia-hygiene.json", json.dumps({"schema_version": 1, "profile": "plugin"}))
    for rf in hygiene_profiles.PLUGIN_REQUIRED_TOP_FILES:
        _write(root / rf, f"# {rf}\n")
    _write(
        root / "registry/plugins.json",
        json.dumps(
            {
                "plugins": [
                    {
                        "id": "cb1-hdr",
                        "path": "plugins/cb1-hdr",
                        "license": "GPL-2.0-or-later",
                        "outputs": ["libpaeonia_cb1_hdr.so"],
                    },
                    {"id": "ext-demo", "external_repo": "PaeoniaOS/ext-demo"},
                ]
            }
        ),
    )
    _write(
        root / "plugins/cb1-hdr/plugin.json",
        json.dumps(
            {
                "license": "GPL-2.0-or-later",
                "soname": "libpaeonia_cb1_hdr.so",
                "sinks": {"generic": {"target_install_path": "/vendor/lib64/libpaeonia_cb1_hdr.so"}},
            }
        ),
    )
    _write(root / "plugins/cb1-hdr/LICENSE", "GPL-2.0-or-later\n")
    _write(root / "plugins/cb1-hdr/src/hdr.c", "/* SPDX-License-Identifier: GPL-2.0-or-later */\nint hdr(void) { return 0; }\n")


class TestVisibilityFuse(unittest.TestCase):
    def test_visibility_fuse_negative_and_positive_matrix(self) -> None:
        negatives = [
            ("xiaomi-dijun-firmware", "PaeoniaOS-Devices/xiaomi-dijun-firmware", "false", "false", "-firmware/-dev/-private"),
            ("xiaomi-xring-o1-bsp-dev", "PaeoniaOS-Devices/xiaomi-xring-o1-bsp-dev", "false", "false", "-firmware/-dev/-private"),
            ("internal-staging-private", "PaeoniaOS-Devices/internal-staging-private", "false", "false", "-firmware/-dev/-private"),
            ("XIAOMI-DIJUN-FIRMWARE", "PaeoniaOS-Devices/XIAOMI-DIJUN-FIRMWARE", "false", "false", "-firmware/-dev/-private"),
            ("qualcomm-sm8850-bsp", "PaeoniaOS-Devices/qualcomm-sm8850-bsp", "false", "true", "incubation_mode=true"),
            ("xiaomi-dijun-firmware", "PaeoniaOS-Devices/xiaomi-dijun-firmware", "", "false", "-firmware/-dev/-private"),
        ]
        for name, full, priv, inc, snippet in negatives:
            rc, lines = hygiene_profiles.evaluate_visibility_fuse(name, full, priv, inc)
            self.assertEqual(rc, 1)
            self.assertTrue(any(snippet in ln for ln in lines), lines)

        positives = [
            ("xiaomi-dijun-firmware", "PaeoniaOS-Devices/xiaomi-dijun-firmware", "true", "false"),
            ("qualcomm-sm8850-bsp", "PaeoniaOS-Devices/qualcomm-sm8850-bsp", "true", "true"),
            ("core", "PaeoniaOS/core", "false", "false"),
            ("xiaomi-dijun-fw-tools", "PaeoniaOS-Devices/xiaomi-dijun-fw-tools", "false", "false"),
            (".github", "PaeoniaOS/.github", "false", "false"),
        ]
        for name, full, priv, inc in positives:
            rc, lines = hygiene_profiles.evaluate_visibility_fuse(name, full, priv, inc)
            self.assertEqual(rc, 0)
            self.assertIn("VISIBILITY_FUSE_PASS", lines[0])

    def test_cli_visibility_fuse_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            rep = hygiene_gate.run_gate(
                Path(td),
                visibility_fuse=True,
                repo_name="demo-firmware",
                repo_full_name="PaeoniaOS-Devices/demo-firmware",
                repo_private="false",
                check_dco=False,
            )
            self.assertFalse(rep["ok"])
            self.assertEqual(rep["profile_source"], "visibility_fuse")


class TestCommonAndSecurityChecks(unittest.TestCase):
    def test_default_profile_clean_and_symlinked_ancestor_root(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            real_root = base / "real_repo"
            _write(real_root / "README.md", "# Clean\n\n| A | B |\n| :--- | :--- |\n| 1 | 2 |\n")
            _write(real_root / "docs/logo.png", b"\x89PNG\r\n\x1a\n")
            _write(real_root / "scripts/run.bat", b"@echo off\r\nset /p X=\"Enter choice: \"\r\necho %X%\r\n")
            os.symlink("README.md", real_root / "README_LINK.md")
            link_root = base / "ancestor_link"
            os.symlink(real_root, link_root)

            rep = hygiene_gate.run_gate(link_root, profile="default", check_dco=False)
            self.assertTrue(rep["ok"], rep["failures"])
            self.assertEqual(rep["profile"], "default")

    def test_symlink_escape_broken_and_dir_cycle_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            outside = _write(base / "outside.txt", "secret\n")
            root = base / "repo"
            _write(root / "a/file.txt", "ok\n")
            os.symlink(str(outside), root / "abs_escape.txt")
            os.symlink("../outside.txt", root / "rel_escape.txt")
            os.symlink("missing.txt", root / "broken.txt")
            os.symlink("../a", root / "a/self_cycle")

            rep = hygiene_gate.run_gate(root, profile="default", check_dco=False)
            self.assertFalse(rep["ok"])
            joined = "\n".join(rep["failures"])
            self.assertIn("symlink_escape:abs_escape.txt", joined)
            self.assertIn("symlink_escape:rel_escape.txt", joined)
            self.assertIn("broken_symlink:broken.txt", joined)
            self.assertIn("symlink_dir_cycle:", joined)

    def test_safe_repo_path_rejects_dot_and_dot_slash(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for bad_rel in ("", ".", "./", "..", "../x", "a/../../b", "a\\b", "a\x00b"):
                with self.assertRaises(hygiene_common.PathSafetyError, msg=f"should reject {bad_rel!r}"):
                    hygiene_common.ensure_safe_repo_path(root, bad_rel)

    def test_org_gate_dir_not_excluded_and_workflow_has_no_in_repo_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / ".paeonia-org-gate/secret.pem", b"key")
            _write(root / "sub/.paeonia-org-gate/bad.so", b"elf")
            rep = hygiene_gate.run_gate(root, profile="default", check_dco=False)
            self.assertFalse(rep["ok"])
            joined = "\n".join(rep["failures"])
            self.assertIn("forbidden_binary_ext:.paeonia-org-gate/secret.pem", joined)
            self.assertIn("forbidden_binary_ext:sub/.paeonia-org-gate/bad.so", joined)

        wf_text = (REPO_ROOT / ".github/workflows/reusable-hygiene-gate.yml").read_text(encoding="utf-8")
        self.assertNotIn("path: .paeonia-org-gate", wf_text)
        self.assertNotIn("repository: PaeoniaOS/.github", wf_text)
        self.assertNotIn("rm -rf", wf_text)
        self.assertIn("GITHUB_REPOSITORY", wf_text)
        self.assertIn("mktemp -d", wf_text)
        # Ensure run: block of Run PaeoniaOS Public Hygiene & DCO Gate has zero expression interpolation
        gate_section = wf_text.split("name: Run PaeoniaOS Public Hygiene & DCO Gate", 1)[1]
        gate_run = gate_section.split("run: |", 1)[1]
        self.assertNotIn("$" + "{{", gate_run)
        bash_chk = subprocess.run(["bash", "-n"], input=gate_run, text=True, capture_output=True, check=False)
        self.assertEqual(bash_chk.returncode, 0, bash_chk.stderr)

    def test_self_gate_exemption_restricted_to_org_profile(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(
                root / "scripts/hygiene_gate.py",
                "\n".join(
                    [
                        "tok = 'ghp_" + "B" * 24 + "'",
                        "leak = 'paeonia-" + "store'",
                        "home = '/" + "home/alice/work/x.py'",
                    ]
                )
                + "\n",
            )
            rep_default = hygiene_gate.run_gate(root, profile="default", check_dco=False)
            self.assertFalse(rep_default["ok"])
            joined = "\n".join(rep_default["failures"])
            self.assertIn("secret_token:scripts/hygiene_gate.py", joined)
            self.assertIn("restricted_private_repo_leak:scripts/hygiene_gate.py", joined)
            self.assertIn("host_user_home:scripts/hygiene_gate.py", joined)

            rep_org = hygiene_gate.run_gate(root, profile="org", check_dco=False)
            self.assertTrue(rep_org["ok"], rep_org["failures"])

            _write(root / "scripts/hygiene_gate.py", "-----BEGIN OPENSSH " + "PRIVATE KEY-----\n")
            rep_org_key = hygiene_gate.run_gate(root, profile="org", check_dco=False)
            self.assertFalse(rep_org_key["ok"])
            self.assertIn("private_key_pem:scripts/hygiene_gate.py", "\n".join(rep_org_key["failures"]))

    def test_private_repo_urls_dot_git_and_incubating_prefixes_blocked(self) -> None:
        blocked_urls = [
            "https://github.com/PaeoniaOS-Devices/demo-firmware.git",
            "https://github.com/PaeoniaOS-Devices/demo-overlay.git/",
            "https://github.com/PaeoniaOS-Devices/qualcomm-common.git",
            "https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-bsp",
            "https://github.com/PaeoniaOS-Devices/qualcomm-sdm660-kernel.git",
            "https://github.com/PaeoniaOS-Devices/mediatek-mt6891-bsp.git",
            "https://github.com/PaeoniaOS-Devices/apple-a9-bsp",
            "https://raw.githubusercontent.com/PaeoniaOS-Devices/apple-a9-kernel/main/README.md",
        ]
        for idx, url in enumerate(blocked_urls):
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                _write(root / f"doc_{idx}.md", f"See {url}\n")
                rep = hygiene_gate.run_gate(root, profile="default", check_dco=False)
                self.assertFalse(rep["ok"], f"URL should be blocked: {url}")
                self.assertIn(f"private_repo_url_in_docs:doc_{idx}.md", "\n".join(rep["failures"]))

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(
                root / "public.md",
                "https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp\n"
                "https://github.com/PaeoniaOS-Devices/xiaomi-dijun-fw-tools\n",
            )
            rep_ok = hygiene_gate.run_gate(root, profile="default", check_dco=False)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])

    def test_binaries_images_bat_secrets_urls_and_tables(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / "bad.so", b"not-empty")
            _write(root / "libfoo.so.1", b"not-empty")
            _write(root / "secret.pem", b"key")
            _write(root / "nul.txt", b"abc\x00def")
            _write(root / "outside.png", b"\x89PNG")
            _write(root / "bad_bom.bat", b"\xef\xbb\xbf@echo off\r\n")
            _write(root / "bad_lf.bat", b"@echo off\nchcp 65001\nset /p X=\"a^(b^)\"\n")
            _write(root / "bad_utf8.bat", "echo 中文\r\n".encode("utf-8"))
            _write(
                root / "leak.md",
                "\n".join(
                    [
                        "See /" + "home/alice/work/file.c",
                        "See /Users/bob/src/a.c",
                        "-----BEGIN OPENSSH " + "PRIVATE KEY-----",
                        "tok=ghp_" + "A" * 24,
                        "https://paeoniaos.github" + ".io/docs/start",
                        "https://github.com/PaeoniaOS/" + "paeonia-" + "store",
                        "https://github.com/PaeoniaOS-Devices/demo-firmware",
                        "https://github.com/Hi-Jiajun/" + "uni" + "su",
                        "https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.md",
                        "| C1 | C2 |",
                        "| :--- | :--- |",
                        "| broken | row | extra |",
                    ]
                )
                + "\n",
            )

            rep = hygiene_gate.run_gate(root, profile="default", check_dco=False)
            self.assertFalse(rep["ok"])
            joined = "\n".join(rep["failures"])
            for expected in (
                "forbidden_binary_ext:bad.so",
                "forbidden_binary_ext:libfoo.so.1",
                "forbidden_binary_ext:secret.pem",
                "binary_nul_blob:nul.txt",
                "disallowed_image_location:outside.png",
                "bat_utf8_bom:bad_bom.bat",
                "bat_non_crlf:bad_lf.bat",
                "bat_chcp_65001:bad_lf.bat",
                "bat_set_p_caret:bad_lf.bat",
                "bat_non_ascii:bad_utf8.bat",
                "host_user_home:leak.md",
                "macos_user_home:leak.md",
                "private_key_pem:leak.md",
                "secret_token:leak.md",
                "legacy_github_io_docs_url:leak.md",
                "restricted_private_repo_leak:leak.md",
                "private_repo_url_in_docs:leak.md",
                "archived_unisu_url_regression:leak.md",
                "dead_sponsor_md_link:leak.md",
                "md_table_col_collapse:leak.md:12",
            ):
                self.assertIn(expected, joined)

    def test_incubation_mode_softens_blobs_but_keeps_secrets_hard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / "blob.bin", b"\x01\x02")
            _write(root / "notes.md", "path /" + "home/alice/x/\n")
            rep_soft = hygiene_gate.run_gate(root, profile="default", incubation_mode=True, check_dco=False)
            self.assertTrue(rep_soft["ok"], rep_soft["failures"])
            self.assertGreaterEqual(len(rep_soft["warnings"]), 2)

            _write(root / "key.pem", b"-----BEGIN " + b"PRIVATE KEY-----")
            rep_hard = hygiene_gate.run_gate(root, profile="default", incubation_mode=True, check_dco=False)
            self.assertFalse(rep_hard["ok"])
            self.assertTrue(any("key.pem" in item for item in rep_hard["failures"]))

    def test_dco_check_and_pr_range(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            base_sha = _git_init_and_commit(
                root,
                "init: base\n\nSigned-off-by: Test Bot <bot@example.com>\n",
                "README.md",
                "# Base\n",
            )
            rep_ok = hygiene_gate.run_gate(root, profile="default", check_dco=True)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])
            self.assertEqual(rep_ok["checked_commits"], 1)

            _write(root / "a.txt", "hello\n")
            subprocess.check_call(["git", "-C", str(root), "add", "a.txt"])
            subprocess.check_call(["git", "-C", str(root), "commit", "-q", "-m", "chore: unsigned commit"])
            head_sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()

            rep_fail = hygiene_gate.run_gate(
                root,
                profile="default",
                check_dco=True,
                env={"EVENT_NAME": "pull_request", "PR_BASE_SHA": base_sha, "PR_HEAD_SHA": head_sha},
            )
            self.assertFalse(rep_fail["ok"])
            self.assertTrue(any("missing_dco_signoff:" in f for f in rep_fail["failures"]))


class TestProfileSpecificRules(unittest.TestCase):
    def test_docs_profile_cname_robots_vue_spdx_and_uniodeck(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / ".paeonia-hygiene.json", json.dumps({"schema_version": 1, "profile": "docs"}))
            _write(root / "docs/public/CNAME", b"paeoniaos.com\n")
            _write(
                root / "docs/public/robots.txt",
                "User-agent: *\nAllow: /\nSitemap: https://paeoniaos.com/sitemap.xml\n",
            )
            _write(root / "docs/Comp.vue", "<!-- SPDX-License-Identifier: Apache-2.0 -->\n<template><div /></template>\n")
            rep_ok = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])
            self.assertEqual(rep_ok["profile"], "docs")
            self.assertEqual(rep_ok["profile_source"], "config")

            _write(root / "docs/public/CNAME", b"wrong.example\n")
            _write(root / "docs/public/robots.txt", "User-agent: *\nDisallow: /\n")
            _write(root / "docs/NoSpdx.vue", "<template><div /></template>\n")
            _write(root / "docs/link.md", "See https://github.com/PaeoniaOS/uni" + "odeck\n")
            rep_bad = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad["ok"])
            joined = "\n".join(rep_bad["failures"])
            for expected in (
                "bad_docs_cname_content",
                "bad_docs_robots_disallow",
                "bad_docs_robots_sitemap",
                "missing_vue_spdx:docs/NoSpdx.vue",
                "dead_uniodeck_link:docs/link.md",
            ):
                self.assertIn(expected, joined)

            # Symlink CNAME and robots.txt must be rejected
            _write(root / "real_cname.txt", b"paeoniaos.com\n")
            _write(root / "real_robots.txt", "User-agent: *\nAllow: /\nSitemap: https://paeoniaos.com/sitemap.xml\n")
            (root / "docs/public/CNAME").unlink()
            (root / "docs/public/robots.txt").unlink()
            os.symlink("../../real_cname.txt", root / "docs/public/CNAME")
            os.symlink("../../real_robots.txt", root / "docs/public/robots.txt")
            rep_sym = hygiene_gate.run_gate(root, profile="docs", check_dco=False)
            self.assertFalse(rep_sym["ok"])
            sym_joined = "\n".join(rep_sym["failures"])
            self.assertIn("bad_docs_cname_type:docs/public/CNAME", sym_joined)
            self.assertIn("bad_docs_robots_type:docs/public/robots.txt", sym_joined)

    def test_core_profile_notice_java_spdx_and_uniodeck(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / ".paeonia-hygiene.json", json.dumps({"schema_version": 1, "profile": "core"}))
            _write(root / "NOTICE", "PaeoniaOS Core Notices\n")
            _write(root / "src/App.java", "// SPDX-License-Identifier: Apache-2.0\nclass App {}\n")
            rep_ok = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])

            (root / "NOTICE").write_text("", encoding="utf-8")
            _write(root / "src/NoSpdx.java", "class NoSpdx {}\n")
            _write(root / "README.md", "Old /tools/uni" + "odeck page\n")
            rep_bad = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad["ok"])
            joined = "\n".join(rep_bad["failures"])
            self.assertIn("missing_root_notice:NOTICE", joined)
            self.assertIn("missing_java_spdx:src/NoSpdx.java", joined)
            self.assertIn("dead_uniodeck_link:README.md", joined)

    def test_recovery_profile_spdx_simsun_images_cjk_and_tracked_mode(self) -> None:
        self.assertFalse(hygiene_spdx.is_gpl_violation("GPL-2.0-only WITH Linux-syscall-note"))
        self.assertFalse(hygiene_spdx.is_gpl_violation("Apache-2.0 OR GPL-2.0-only"))
        self.assertTrue(hygiene_spdx.is_gpl_violation("GPL-2.0-only"))
        self.assertTrue(hygiene_spdx.is_gpl_violation("Apache-2.0 AND GPL-2.0-only"))
        self.assertEqual(hygiene_spdx.extract_spdx('const char *s = "SPDX-License-Identifier: GPL-2.0-only";\n'), [])

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _write(root / ".paeonia-hygiene.json", json.dumps({"schema_version": 1, "profile": "recovery"}))
            _write(root / "README.md", "[简体中文](README.zh-CN.md)\n\n# Clean English Doc\n")
            _write(root / "README.zh-CN.md", "# 中文文档\n")
            _write(root / "NOTICE", "simsun.woff is excluded.\n")
            _write(root / "uapi.h", "/* SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note */\n")
            _git_init_and_commit(
                root,
                "init: recovery clean\n\nSigned-off-by: Test Bot <bot@example.com>\n",
                ".paeonia-hygiene.json",
                json.dumps({"schema_version": 1, "profile": "recovery"}),
            )
            subprocess.check_call(["git", "-C", str(root), "add", "README.md", "README.zh-CN.md", "NOTICE", "uapi.h"])
            subprocess.check_call(
                ["git", "-C", str(root), "commit", "-q", "-s", "-m", "feat: add clean recovery files"]
            )
            rep_ok = hygiene_gate.run_gate(root, profile="auto", check_dco=True)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])
            self.assertEqual(rep_ok["profile"], "recovery")

            _write(root / "docs/pic.png", b"\x89PNG")
            _write(root / "bad_gpl.c", "// SPDX-License-Identifier: GPL-2.0-only\nint x;\n")
            _write(root / "fonts/simsun_fake.txt", "font\n")
            os.symlink("step2.txt", root / "fonts/alias.txt")
            os.symlink("simsun_fake.txt", root / "fonts/step2.txt")
            _write(root / "css.txt", "url(simsun.woff)\n")
            _write(root / "guide.md", "# Guide\n\n这里不应出现中文\n")
            subprocess.check_call(
                [
                    "git",
                    "-C",
                    str(root),
                    "add",
                    "docs/pic.png",
                    "bad_gpl.c",
                    "fonts/simsun_fake.txt",
                    "fonts/alias.txt",
                    "fonts/step2.txt",
                    "css.txt",
                    "guide.md",
                ]
            )
            rep_bad = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad["ok"])
            joined = "\n".join(rep_bad["failures"])
            for expected in (
                "forbidden_image:docs/pic.png",
                "gpl_in_permissive:bad_gpl.c",
                "forbidden_commercial_font_file:fonts/simsun_fake.txt",
                "forbidden_commercial_font_file:fonts/alias.txt",
                "forbidden_commercial_font_ref:css.txt",
                "cjk_in_en_md:guide.md",
            ):
                self.assertIn(expected, joined)

    def test_plugin_profile_registry_spdx_stale_soname_and_top_files(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            _make_valid_plugin_repo(root)
            rep_ok = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertTrue(rep_ok["ok"], rep_ok["failures"])
            self.assertEqual(rep_ok["profile"], "plugin")

            (root / "Makefile").unlink()
            _write(root / "plugins/cb1-hdr/src/no_spdx.c", "int y = 0;\n")
            _write(root / "plugins/cb1-hdr/src/gpl3.h", "/* SPDX-License-Identifier: GPL-3.0-only */\n")
            _write(root / "plugins/cb1-hdr/src/gpl3_lower.h", "/* SPDX-License-Identifier: gpl-3.0-or-later */\n")
            _write(root / "docs_note.txt", "old libdijun_cb1_" + "dyn_hdr.so\n")
            _write(
                root / "plugins/cb1-hdr/plugin.json",
                json.dumps(
                    {
                        "license": "MIT",
                        "soname": "libwrong.so",
                        "sinks": {"generic": {"target_install_path": "/vendor/lib64/other.so"}},
                    }
                ),
            )
            rep_bad = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad["ok"])
            joined = "\n".join(rep_bad["failures"])
            for expected in (
                "missing_required_top_file:Makefile",
                "missing_c_spdx:plugins/cb1-hdr/src/no_spdx.c",
                "disallowed_gpl3_in_cb1_hdr:plugins/cb1-hdr/src/gpl3.h",
                "disallowed_gpl3_in_cb1_hdr:plugins/cb1-hdr/src/gpl3_lower.h",
                "stale_so_name:docs_note.txt",
                "plugin_license_mismatch:cb1-hdr",
                "plugin_soname_missing_in_outputs:cb1-hdr:libwrong.so",
                "plugin_sink_target_mismatch:cb1-hdr:generic",
            ):
                self.assertIn(expected, joined)

        # Empty or missing license in BOTH registry and plugin.json must be rejected
        for lic_val in ("", "   ", None):
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                _make_valid_plugin_repo(root)
                reg_entry = {"id": "cb1-hdr", "path": "plugins/cb1-hdr", "outputs": ["libpaeonia_cb1_hdr.so"]}
                meta_obj = {
                    "soname": "libpaeonia_cb1_hdr.so",
                    "sinks": {"generic": {"target_install_path": "/vendor/lib64/libpaeonia_cb1_hdr.so"}},
                }
                if lic_val is not None:
                    reg_entry["license"] = lic_val
                    meta_obj["license"] = lic_val
                _write(root / "registry/plugins.json", json.dumps({"plugins": [reg_entry]}))
                _write(root / "plugins/cb1-hdr/plugin.json", json.dumps(meta_obj))
                rep_empty = hygiene_gate.run_gate(root, profile="plugin", check_dco=False)
                self.assertFalse(rep_empty["ok"], f"license={lic_val!r} should fail")
                self.assertIn("plugin_license_mismatch:cb1-hdr", "\n".join(rep_empty["failures"]))

    def test_config_symlink_and_malformed_json_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            real_cfg = _write(root / "real.json", json.dumps({"schema_version": 1, "profile": "docs"}))
            os.symlink(real_cfg.name, root / ".paeonia-hygiene.json")
            rep_sym = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_sym["ok"])
            self.assertTrue(any("config_error:" in f for f in rep_sym["failures"]))

            (root / ".paeonia-hygiene.json").unlink()
            _write(root / ".paeonia-hygiene.json", "{malformed")
            rep_bad_json = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad_json["ok"])
            self.assertTrue(any("config_error:" in f for f in rep_bad_json["failures"]))

            _write(root / ".paeonia-hygiene.json", json.dumps({"schema_version": 1, "profile": "unknown"}))
            rep_bad_prof = hygiene_gate.run_gate(root, profile="auto", check_dco=False)
            self.assertFalse(rep_bad_prof["ok"])

    def test_org_profile_self_check_cli_json(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-O", "-B", str(REPO_ROOT / "scripts/hygiene_gate.py"), "--root", str(REPO_ROOT), "--profile", "org", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["profile"], "org")


if __name__ == "__main__":
    unittest.main()
