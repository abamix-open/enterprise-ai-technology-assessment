"""Build a self-contained static catalogue from validated public records."""

import argparse
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/validation"))
from validate import read_json, validate_catalogue, validators


def build(output):
    validate_catalogue(validators(), ROOT)
    index = read_json(ROOT / "catalogue/index.json")
    taxonomy = read_json(ROOT / "taxonomy/technology-taxonomy.json")
    assessments = {}
    for path in sorted((ROOT / "assessments").rglob("assessment.json")):
        record = read_json(path)
        criteria = path.with_name("criteria.json")
        assessments[record["id"]] = {
            **record,
            "report": path.with_name("report.md").relative_to(ROOT).as_posix(),
            "evidence": read_json(path.with_name("evidence.json")),
            "criteria": read_json(criteria) if criteria.is_file() else [],
        }
    radar = [read_json(p) for p in sorted((ROOT / "radar").glob("*.json"))]
    tools = [read_json(ROOT / "catalogue/tools" / f"{key}.json") for key in index["tools"]]
    data = {"domains": taxonomy["domains"], "taxonomyStage": taxonomy["stage"],
            "tools": tools, "assessments": assessments, "radar": radar}
    template = (ROOT / "explorer/index.html").read_text()
    output.mkdir(parents=True, exist_ok=False)
    (output / "index.html").write_text(
        template.replace("@@PUBLIC_RECORDS@@", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")),
        encoding="utf-8",
    )
    for name in ("app.js", "style.css"):
        shutil.copyfile(ROOT / "explorer" / name, output / name)
    reports = {record["report"] for record in assessments.values()}
    legacy_phoenix = "assessments/AI-021/arize-phoenix-assessment-v1.0.md"
    if (ROOT / legacy_phoenix).is_file():
        reports.add(legacy_phoenix)
    for name in sorted(reports):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    shutil.copyfile(ROOT / "LICENSE", output / "LICENSE")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for static hosting")
    build(parser.parse_args().output)
