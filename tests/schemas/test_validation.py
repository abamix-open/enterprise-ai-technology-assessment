import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

from scripts.validation.validate import ROOT, check_staging, read_json, validate_bundle, validate_catalogue, validators


class CatalogueValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schemas = validators()

    def setUp(self):
        self.bundle = read_json(ROOT / "tests" / "fixtures" / "valid-bundle.json")

    def validate(self):
        validate_bundle(self.bundle, self.schemas)

    def test_public_catalogue(self):
        validate_catalogue(self.schemas)

    def test_cli_rejects_malformed_installed_records_and_hash_mismatches(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("scripts", "schemas", "taxonomy", "catalogue", "assessments", "radar", "tests"):
                shutil.copytree(ROOT / name, root / name)
            command = [
                sys.executable, "scripts/validation/validate.py",
                "--bundle", "tests/fixtures/valid-bundle.json",
            ]
            valid = subprocess.run(command, cwd=root, capture_output=True, text=True)
            self.assertEqual(valid.returncode, 0, valid.stderr)
            snapshot = root / "assessments/individual/AI-021/2026-12-05/1"
            for path, replacement, expected in (
                (snapshot / "assessment.json", b"{}", "required property"),
                (snapshot / "evidence.json", b"[]", "unknown evidence"),
                (root / "radar/AI-021-20261205-01.json", b"{}", "required property"),
                (snapshot / "report.md", b"changed", "Digest mismatch"),
            ):
                with self.subTest(path=path.name):
                    original = path.read_bytes()
                    try:
                        path.write_bytes(replacement)
                        result = subprocess.run(command, cwd=root, capture_output=True, text=True)
                        self.assertEqual(result.returncode, 1, result.stdout)
                        self.assertIn(expected, result.stderr)
                    finally:
                        path.write_bytes(original)

    def test_second_release_preserves_historical_index_hashes(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("schemas", "taxonomy", "catalogue", "assessments", "radar"):
                shutil.copytree(ROOT / name, root / name)
            phoenix = root / "assessments/individual/AI-021/2026-12-05/1/manifest.json"
            original = phoenix.read_bytes()
            phoenix_release = json.loads(original)
            old_index = root / "catalogue/history" / phoenix_release["id"] / "index.json"
            archived_bytes = old_index.read_bytes()

            tool = self.bundle["tools"][0]
            assessment = self.bundle["assessments"][0]
            evidence = self.bundle["evidence"]
            criteria = self.bundle["criteria"]
            radar = self.bundle["radar"][0]
            manifest = self.bundle["manifests"][0]
            snapshot = root / "assessments/individual" / tool["id"] / assessment["date"] / "1"
            snapshot.mkdir(parents=True)
            radar_path = root / "radar" / f"{radar['id']}.json"
            tool_path = root / "catalogue/tools" / f"{tool['id']}.json"
            live_index = root / "catalogue/index.json"
            existing_index = read_json(live_index)
            existing_index["tools"] = sorted([*existing_index["tools"], tool["id"]])
            records = {
                tool_path: tool, radar_path: radar, snapshot / "assessment.json": assessment,
                snapshot / "criteria.json": criteria, snapshot / "evidence.json": evidence,
                live_index: existing_index,
            }
            for path, record in records.items():
                path.write_text(json.dumps(record) + "\n")
            for name in ("report.md", "review-summary.md"):
                (snapshot / name).write_text("Synthetic second release\n")
            files = [*records, snapshot / "report.md", snapshot / "review-summary.md"]
            manifest["files"] = [
                {"path": path.relative_to(root).as_posix(),
                 "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                for path in files
            ]
            (snapshot / "manifest.json").write_text(json.dumps(manifest))
            new_index = root / "catalogue/history" / manifest["id"] / "index.json"
            new_index.parent.mkdir(parents=True)
            shutil.copyfile(live_index, new_index)
            live_bytes = live_index.read_bytes()

            validate_catalogue(self.schemas, root)
            self.assertEqual(phoenix.read_bytes(), original)
            self.assertEqual(old_index.read_bytes(), archived_bytes)
            self.assertNotEqual(live_bytes, archived_bytes)

            old_index.write_bytes(live_bytes)
            with self.assertRaisesRegex(ValueError, "Digest mismatch: catalogue/history/"):
                validate_catalogue(self.schemas, root)
            old_index.unlink()
            with self.assertRaisesRegex(ValueError, "Missing or invalid installed manifest file: catalogue/history/"):
                validate_catalogue(self.schemas, root)
            old_index.write_bytes(archived_bytes)

            live_index.write_bytes(archived_bytes)
            with self.assertRaisesRegex(ValueError, "sorted canonical tool IDs"):
                validate_catalogue(self.schemas, root)
            live_index.write_bytes(live_bytes)
            (snapshot / "report.md").write_text("Changed immutable report")
            with self.assertRaisesRegex(ValueError, "Digest mismatch: assessments/"):
                validate_catalogue(self.schemas, root)

    def test_valid_bundle(self):
        self.validate()

    def test_missing_field(self):
        del self.bundle["assessments"][0]["sections"]["swot"]
        with self.assertRaises(ValidationError):
            self.validate()

    def test_unexpected_property(self):
        self.bundle["tools"][0]["unexpected_material"] = "synthetic data"
        with self.assertRaises(ValidationError):
            self.validate()

    def test_invalid_date(self):
        self.bundle["evidence"][0]["access_date"] = "2026-02-30"
        with self.assertRaises(ValidationError):
            self.validate()

    def test_duplicate_id(self):
        self.bundle["tools"].append(self.bundle["tools"][0].copy())
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.validate()

    def test_dangling_evidence(self):
        self.bundle["evidence"].clear()
        with self.assertRaisesRegex(ValueError, "unknown evidence"):
            self.validate()

    def test_radar_requires_assessment(self):
        self.bundle["assessments"].clear()
        self.bundle["criteria"].clear()
        with self.assertRaisesRegex(ValueError, "radar requires"):
            self.validate()

    def test_unsupported_version(self):
        self.bundle["assessments"][0]["schema_version"] = "2.0.0"
        with self.assertRaisesRegex(ValueError, "unsupported schema_version"):
            self.validate()

    def test_manifest_rejects_traversal(self):
        self.bundle["manifests"][0]["files"][0]["path"] = "../report.md"
        with self.assertRaises(ValidationError):
            self.validate()

    def test_staged_paths_and_hashes(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "report.md"
            path.write_bytes(b"synthetic report")
            manifest = {"files": [{"path": "report.md", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}]}
            check_staging(manifest, root)
            path.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "Digest mismatch"):
                check_staging(manifest, root)
            (root / "extra.md").write_bytes(b"unapproved")
            with self.assertRaisesRegex(ValueError, "paths differ"):
                check_staging(manifest, root)

    def test_duplicate_json_property(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "record.json"
            path.write_text('{"id": 1, "id": 2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate JSON property"):
                read_json(path)


if __name__ == "__main__":
    unittest.main()
