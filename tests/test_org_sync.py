#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for explicit org-sync manifest verification, atomic sync, rollback, and symlink defense."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import sync_org_templates

REPO_ROOT = Path(__file__).resolve().parents[1]


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _build_fixture(base: Path) -> tuple[Path, Path]:
    src = base / "src_org"
    dst = base / "dst_org"
    dst.mkdir(parents=True)
    sec = _write(src / "SECURITY.md", "# Security Policy\n")
    os.chmod(sec, 0o644)
    pr_wf = _write(
        src / ".github/workflows/pr-assistant.yml",
        "jobs:\n  pr-assistant:\n    uses: ./.github/workflows/reusable-pr-assistant.yml\n",
    )
    os.chmod(pr_wf, 0o644)
    stale_wf = _write(
        src / ".github/workflows/stale.yml",
        "jobs:\n  stale:\n    uses: ./.github/workflows/reusable-stale.yml\n",
    )
    os.chmod(stale_wf, 0o644)
    _write(
        src / "org-sync/sync-manifest.json",
        json.dumps(
            {
                "schema_version": 1,
                "source_org": "PaeoniaOS/.github",
                "target_org": "PaeoniaOS-Devices/.github",
                "templates": [
                    {"path": "SECURITY.md", "mode": "copy"},
                    {
                        "path": ".github/workflows/pr-assistant.yml",
                        "mode": "transform",
                        "replacements": [
                            {
                                "old": "uses: ./.github/workflows/reusable-pr-assistant.yml",
                                "new": "uses: PaeoniaOS/.github/.github/workflows/reusable-pr-assistant.yml@main",
                            }
                        ],
                    },
                    {
                        "path": ".github/workflows/stale.yml",
                        "mode": "transform",
                        "replacements": [
                            {
                                "old": "uses: ./.github/workflows/reusable-stale.yml",
                                "new": "uses: PaeoniaOS/.github/.github/workflows/reusable-stale.yml@main",
                            }
                        ],
                    },
                ],
                "preserved_target_only": ["TEAM-GOVERNANCE.md"],
            }
        ),
    )
    _write(dst / "TEAM-GOVERNANCE.md", "# Devices Governance\n")
    return src, dst


class TestOrgTemplateSync(unittest.TestCase):
    def test_apply_check_idempotent_and_preserved_untouched(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            src, dst = _build_fixture(Path(td))
            chk0 = sync_org_templates.check_sync(src, dst)
            self.assertFalse(chk0["ok"])
            self.assertIn("missing_target:SECURITY.md", chk0["drifts"])

            res1 = sync_org_templates.apply_sync(src, dst)
            self.assertTrue(res1["ok"])
            self.assertEqual(len(res1["updated"]), 3)
            self.assertEqual(stat.S_IMODE((dst / "SECURITY.md").lstat().st_mode), 0o644)
            self.assertEqual(stat.S_IMODE((dst / ".github/workflows/pr-assistant.yml").lstat().st_mode), 0o644)
            self.assertIn(
                "PaeoniaOS/.github/.github/workflows/reusable-pr-assistant.yml@main",
                (dst / ".github/workflows/pr-assistant.yml").read_text(encoding="utf-8"),
            )
            self.assertEqual((dst / "TEAM-GOVERNANCE.md").read_text(encoding="utf-8"), "# Devices Governance\n")

            chk1 = sync_org_templates.check_sync(src, dst)
            self.assertTrue(chk1["ok"], chk1["drifts"])

            res2 = sync_org_templates.apply_sync(src, dst)
            self.assertEqual(res2["updated"], [])

            # Mutating synced file triggers drift detection
            _write(dst / "SECURITY.md", "# Drifted\n")
            chk2 = sync_org_templates.check_sync(src, dst)
            self.assertFalse(chk2["ok"])
            self.assertEqual(chk2["drifts"], ["template_drift:SECURITY.md"])

    def test_malformed_manifest_traversal_and_symlinks_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            src, dst = _build_fixture(base)

            # Malformed JSON
            bad_json = _write(base / "bad.json", "{invalid")
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst, bad_json)

            # Path traversal in templates
            trav_manifest = _write(
                base / "trav.json",
                json.dumps(
                    {
                        "schema_version": 1,
                        "templates": [{"path": "../escape.md", "mode": "copy"}],
                        "preserved_target_only": [],
                    }
                ),
            )
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst, trav_manifest)

            # Overlap between templates and preserved_target_only
            overlap_manifest = _write(
                base / "overlap.json",
                json.dumps(
                    {
                        "schema_version": 1,
                        "templates": [{"path": "SECURITY.md", "mode": "copy"}],
                        "preserved_target_only": ["SECURITY.md"],
                    }
                ),
            )
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst, overlap_manifest)

            # Unmatched transform pattern rejected
            unmatched_manifest = _write(
                base / "unmatched.json",
                json.dumps(
                    {
                        "schema_version": 1,
                        "templates": [
                            {
                                "path": "SECURITY.md",
                                "mode": "transform",
                                "replacements": [{"old": "DOES_NOT_EXIST", "new": "X"}],
                            }
                        ],
                        "preserved_target_only": [],
                    }
                ),
            )
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst, unmatched_manifest)

            # Symlink target rejected
            real_out = _write(base / "out.md", "outside\n")
            os.symlink(real_out, dst / "SECURITY.md")
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.apply_sync(src, dst)
            (dst / "SECURITY.md").unlink()

            # Symlink source template rejected in both check and apply
            (src / "SECURITY.md").unlink()
            os.symlink(real_out, src / "SECURITY.md")
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst)
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.apply_sync(src, dst)
            (src / "SECURITY.md").unlink()
            _write(src / "SECURITY.md", "# Security Policy\n")

            # Symlink manifest rejected
            link_manifest = base / "link_manifest.json"
            os.symlink(src / "org-sync/sync-manifest.json", link_manifest)
            with self.assertRaises(sync_org_templates.SyncError):
                sync_org_templates.check_sync(src, dst, link_manifest)

    def test_atomic_transaction_rollback_on_midway_failure(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            src, dst = _build_fixture(Path(td))
            sec_dst = _write(dst / "SECURITY.md", "# ORIGINAL SECURITY\n")
            os.chmod(sec_dst, 0o640)
            hook_fired = False

            def fail_on_third(rel: str, _tmp: Path, _dst: Path) -> None:
                nonlocal hook_fired
                if rel == ".github/workflows/stale.yml":
                    hook_fired = True
                    # Explicitly prove #1 was overwritten and #2 was really created on disk before failure
                    self.assertEqual((dst / "SECURITY.md").read_text(encoding="utf-8"), "# Security Policy\n")
                    self.assertEqual(stat.S_IMODE((dst / "SECURITY.md").lstat().st_mode), 0o644)
                    self.assertTrue((dst / ".github/workflows/pr-assistant.yml").is_file())
                    raise OSError("simulated disk error on third file")

            with self.assertRaises(OSError):
                sync_org_templates.apply_sync(src, dst, before_replace_hook=fail_on_third)

            self.assertTrue(hook_fired)
            # #1 restored to original bytes & mode, #2 unlinked, #3 absent, empty new dirs removed, zero .tmp left
            self.assertEqual((dst / "SECURITY.md").read_text(encoding="utf-8"), "# ORIGINAL SECURITY\n")
            self.assertEqual(stat.S_IMODE((dst / "SECURITY.md").lstat().st_mode), 0o640)
            self.assertFalse((dst / ".github/workflows/pr-assistant.yml").exists())
            self.assertFalse((dst / ".github/workflows/stale.yml").exists())
            self.assertFalse((dst / ".github").exists())
            leftovers = list(dst.rglob("*.sync.tmp"))
            self.assertEqual(leftovers, [])

    def test_cli_check_json_against_fixture(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            src, dst = _build_fixture(Path(td))
            p_apply = subprocess.run(
                [sys.executable, "-O", "-B", str(REPO_ROOT / "scripts/sync_org_templates.py"), "--source", str(src), "--target", str(dst), "--apply", "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(p_apply.returncode, 0, p_apply.stderr)
            self.assertTrue(json.loads(p_apply.stdout)["ok"])

            p_check = subprocess.run(
                [sys.executable, "-O", "-B", str(REPO_ROOT / "scripts/sync_org_templates.py"), "--source", str(src), "--target", str(dst), "--check"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(p_check.returncode, 0, p_check.stderr)
            self.assertIn("PAEONIA_ORG_SYNC_CHECK=PASS", p_check.stdout)

    def test_sibling_devices_org_zero_drift_if_present(self) -> None:
        sibling = REPO_ROOT.parent.parent / "PaeoniaOS-Devices" / ".github"
        if not sibling.is_dir():
            self.skipTest("sibling PaeoniaOS-Devices/.github not present in single-repo checkout")
        chk = sync_org_templates.check_sync(REPO_ROOT, sibling)
        self.assertTrue(chk["ok"], chk["drifts"])


if __name__ == "__main__":
    unittest.main()
