#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for PaeoniaOS/.github brand SVG manifest verifier and summary renderer."""

from __future__ import annotations

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import brand_manifest

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestBrandManifest(unittest.TestCase):
    def test_live_manifest_passes_and_includes_recovery_svg(self) -> None:
        errors, count = brand_manifest.verify_manifest(REPO_ROOT)
        self.assertEqual(errors, [])
        self.assertGreaterEqual(count, 26)
        manifest = brand_manifest.read_json_object(REPO_ROOT / "brand" / "manifest.json", root=REPO_ROOT)
        sources = {a["source_path"] for a in manifest["assets"]}
        self.assertIn("brand/diagrams/recovery-architecture.svg", sources)
        self.assertIn("brand/ecosystem-map.svg", sources)
        self.assertIn("brand/logo.svg", sources)

    def test_render_ecosystem_summary_valid_and_negative(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            cat_file = tmp / "devices.json"
            cat_file.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "socs": [
                            {"id": "s1", "bsp_visibility": "public", "kernel_visibility": "public"},
                            {"id": "s2", "bsp_visibility": "private", "kernel_visibility": "private"},
                        ],
                        "devices": [
                            {"id": "v/d1", "maintained": True},
                            {"id": "v/d2", "maintained": False},
                            {"id": "v/d3", "maintained": False},
                        ],
                        "candidates": [{"codename": "c1"}],
                        "shared_pools": [{"id": "p1"}],
                    }
                ),
                encoding="utf-8",
            )
            summary = brand_manifest.build_ecosystem_summary(cat_file)
            self.assertEqual(summary["soc_count"], 2)
            self.assertEqual(summary["device_count"], 3)
            self.assertEqual(summary["maintained_count"], 1)
            self.assertEqual(summary["incubating_count"], 2)
            self.assertEqual(summary["public_silicon_platforms"], ["s1"])
            self.assertNotIn("\u00b7", summary["summary_en"] + summary["summary_zh"])

            # Symlink rejected
            link_cat = tmp / "link.json"
            os.symlink(cat_file, link_cat)
            with self.assertRaises(brand_manifest.ManifestError):
                brand_manifest.build_ecosystem_summary(link_cat)

            # Malformed JSON rejected
            bad_cat = tmp / "bad.json"
            bad_cat.write_text("{broken", encoding="utf-8")
            with self.assertRaises(brand_manifest.ManifestError):
                brand_manifest.build_ecosystem_summary(bad_cat)

    def test_negative_tamper_missing_symlink_non_svg_and_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "repo"
            shutil.copytree(REPO_ROOT / "brand", work / "brand")
            errs, _ = brand_manifest.verify_manifest(work)
            self.assertEqual(errs, [])

            # 1. Tamper SVG -> sha256 mismatch
            logo = work / "brand" / "logo.svg"
            orig_bytes = logo.read_bytes()
            logo.write_bytes(orig_bytes + b"\n<!-- tampered -->\n")
            errs_tamper, _ = brand_manifest.verify_manifest(work)
            self.assertTrue(any("sha256 mismatch" in e for e in errs_tamper))
            logo.write_bytes(orig_bytes)

            # 2. Missing SVG -> missing error
            logo.unlink()
            errs_missing, _ = brand_manifest.verify_manifest(work)
            self.assertTrue(any("missing SVG asset" in e for e in errs_missing))

            # 3. Symlink replacing SVG -> symlink rejected
            outside = Path(tmpdir) / "outside.svg"
            outside.write_bytes(orig_bytes)
            os.symlink(outside, logo)
            errs_sym, _ = brand_manifest.verify_manifest(work)
            self.assertTrue(any("Symlink rejected" in e for e in errs_sym))
            logo.unlink()

            # 4. Non-SVG content rejected
            logo.write_text("<html>not svg</html>", encoding="utf-8")
            errs_nonsvg, _ = brand_manifest.verify_manifest(work)
            self.assertTrue(any("valid <svg>" in e for e in errs_nonsvg))
            logo.write_bytes(orig_bytes)

            # 5. Path traversal in manifest rejected
            mpath = work / "brand" / "manifest.json"
            data = json.loads(mpath.read_text(encoding="utf-8"))
            data["assets"][0]["source_path"] = "../outside.svg"
            mpath.write_text(json.dumps(data), encoding="utf-8")
            errs_trav, _ = brand_manifest.verify_manifest(work)
            self.assertTrue(any("Path traversal" in e for e in errs_trav))

    def test_atomic_write_rollback_on_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "manifest.json"
            target.write_text('{"schema_version": 1}\n', encoding="utf-8")

            def _boom(_tmp: Path) -> None:
                raise OSError("simulated failure")

            with self.assertRaises(OSError):
                brand_manifest.atomic_write_text(target, '{"broken": true}\n', before_replace_hook=_boom)
            self.assertEqual(target.read_text(encoding="utf-8"), '{"schema_version": 1}\n')
            self.assertEqual([p for p in Path(tmpdir).iterdir() if p.name.endswith(".tmp")], [])


if __name__ == "__main__":
    unittest.main()
