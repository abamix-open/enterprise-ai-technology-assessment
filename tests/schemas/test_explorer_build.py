import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.generation.build_explorer import ROOT, build


class EmbeddedData(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_data = False
        self.content = []

    def handle_starttag(self, tag, attrs):
        self.in_data = tag == "script" and dict(attrs).get("id") == "data"

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_data = False

    def handle_data(self, data):
        if self.in_data:
            self.content.append(data)


class ExplorerBuildTests(unittest.TestCase):
    def test_build_is_deterministic_and_only_copies_public_reports(self):
        with TemporaryDirectory() as directory:
            first, second = (Path(directory) / name for name in ("first", "second"))
            build(first)
            build(second)
            files = {path.relative_to(first) for path in first.rglob("*") if path.is_file()}
            other = {path.relative_to(second) for path in second.rglob("*") if path.is_file()}
            self.assertEqual(files, other)
            self.assertTrue(all((first / path).read_bytes() == (second / path).read_bytes() for path in files))
            parser = EmbeddedData()
            parser.feed((first / "index.html").read_text())
            data = json.loads("".join(parser.content))
            assessments = data["assessments"]
            paths = {Path(item["report"]) for item in assessments.values()}
            paths |= {path.with_suffix(".md") for path in paths}
            paths.add(Path("assessments/AI-021/arize-phoenix-assessment-v1.0.md"))
            assets = {
                "index.html", "app.js", "style.css", "abamix-logo.svg", "forms.js",
                "forms.css", "kontakt/index.html", "kontakt/formular.html", "LICENSE", "fonts/LICENSE", "fonts/fonts.css",
                "fonts/ibm-plex-sans-latin-400-normal.woff2",
                "fonts/ibm-plex-sans-latin-600-normal.woff2",
            }
            self.assertEqual(files, paths | {Path(name) for name in assets})
            phoenix = assessments["AS-AI-021-20261205-01"]
            self.assertEqual(len(phoenix["evidence"]), 10)
            self.assertEqual(phoenix["criteria"], [])
            page = (first / phoenix["report"]).read_text()
            self.assertIn("<h1>", page)
            self.assertIn("index.html#snapshot-AS-AI-021-20261205-01", page)
            self.assertEqual(phoenix["recommendation"], "Assess")

    def test_reading_view_escapes_raw_html_and_unsafe_links(self):
        from scripts.generation.build_explorer import write_reading_view
        with TemporaryDirectory() as directory:
            output = Path(directory)
            (output / "report.md").write_text(
                "# Report\n\n<script>alert(1)</script>\n\n[Unsafe](javascript:alert)"
            )
            write_reading_view(output, "report.md", "AS-001", "Report")
            page = (output / "report.html").read_text()
            self.assertIn("&lt;script&gt;", page)
            self.assertNotIn("<script>", page)
            self.assertNotIn('href="javascript:', page)

    def test_build_with_catalogue_scale_and_preserved_history(self):
        with TemporaryDirectory() as directory:
            root = Path(directory) / "catalogue-root"
            root.mkdir()
            for name in ("catalogue", "assessments", "radar", "taxonomy", "explorer"):
                shutil.copytree(ROOT / name, root / name)
            shutil.copyfile(ROOT / "LICENSE", root / "LICENSE")
            fixture = (ROOT / "tests/fixtures/valid-bundle.json").read_text()
            index_path = root / "catalogue/index.json"
            index = json.loads(index_path.read_text())
            index["tools"] = sorted([*index["tools"], *(f"TOOL-{number:03d}" for number in range(1, 68))])
            index_path.write_text(json.dumps(index) + "\n")

            expected = {
                json.loads(path.read_text())["id"]
                for path in (root / "assessments").rglob("assessment.json")
            }
            expected_radar = {
                json.loads(path.read_text())["assessment_id"]
                for path in (root / "radar").glob("*.json")
            }
            for number in range(1, 68):
                suffix = f"{number:03d}"
                bundle = json.loads(fixture.replace("-001", f"-{suffix}"))
                tool, = bundle["tools"]
                assessment, = bundle["assessments"]
                radar, = bundle["radar"]
                manifest, = bundle["manifests"]
                expected.add(assessment["id"])
                expected_radar.add(radar["assessment_id"])
                snapshot = root / "assessments/individual" / tool["id"] / assessment["date"] / "1"
                snapshot.mkdir(parents=True)
                records = {
                    root / "catalogue/tools" / f"{tool['id']}.json": tool,
                    root / "radar" / f"{radar['id']}.json": radar,
                    snapshot / "assessment.json": assessment,
                    snapshot / "criteria.json": bundle["criteria"],
                    snapshot / "evidence.json": bundle["evidence"],
                }
                for path, record in records.items():
                    path.write_text(json.dumps(record) + "\n")
                for name in ("report.md", "review-summary.md"):
                    (snapshot / name).write_text("Synthetic catalogue-scale fixture\n")
                paths = [*records, snapshot / "report.md", snapshot / "review-summary.md"]
                manifest["files"] = [
                    {"path": path.relative_to(root).as_posix(),
                     "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                    for path in paths
                ]
                (snapshot / "manifest.json").write_text(json.dumps(manifest))

            output = Path(directory) / "static"
            with patch("scripts.generation.build_explorer.ROOT", root):
                build(output)
            parser = EmbeddedData()
            parser.feed((output / "index.html").read_text())
            data = json.loads("".join(parser.content))
            self.assertEqual([tool["id"] for tool in data["tools"]], index["tools"])
            self.assertEqual(set(data["assessments"]), expected)
            criterion, = data["assessments"]["AS-067"]["criteria"]
            self.assertEqual(criterion["id"], "CR-067")
            self.assertEqual(criterion["observation"], "No results")
            self.assertEqual({entry["assessment_id"] for entry in data["radar"]}, expected_radar)
            self.assertTrue(all((output / row["report"]).is_file() for row in data["assessments"].values()))
