"""Build a self-contained static catalogue from validated public records."""

import argparse
from html import escape
import json
from pathlib import Path
import shutil
import sys

import mistune

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/validation"))
from validate import read_json, validate_catalogue, validators


SITE_POLICY = "default-src 'none'; script-src 'self' https://js.hsforms.net https://js-eu1.hsforms.net; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' https://forms-eu1.hsforms.com; connect-src https://forms-eu1.hsforms.com https://api-eu1.hsforms.com; frame-src 'self' https://forms-eu1.hsforms.com https://js-eu1.hsforms.net; base-uri 'none'; form-action https://forms-eu1.hsforms.com https://api-eu1.hsforms.com"


def site_frame(html, prefix="", *, catalogue=False):
    home = prefix + "index.html"
    for part in ("header", "footer"):
        template = (ROOT / "explorer" / f"{part}.html").read_text(encoding="utf-8")
        markup = template.format(
            home=home,
            catalogue="" if catalogue else home,
            logo=prefix + "abamix-logo.svg",
            contact=prefix + "kontakt/",
            forms_script=prefix + "forms.js",
        )
        html = html.replace(f"@@SITE_{part.upper()}@@", markup)
    return html.replace("@@SITE_POLICY@@", SITE_POLICY)


def write_reading_view(output, report, assessment_id, title):
    source = output / report
    page = source.with_suffix(".html")
    relative = page.relative_to(output)
    prefix = "../" * len(relative.parent.parts)
    back = prefix + "index.html#snapshot-" + escape(assessment_id, quote=True)
    label = escape(title)
    markdown = mistune.create_markdown(escape=True, plugins=["table"])
    body = markdown(source.read_text(encoding="utf-8"))
    page.write_text(
        site_frame(f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="@@SITE_POLICY@@">
<title>{label} · Bewertungsbericht | abamix</title>
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body class="report-page">
<a class="skip" href="#report">Zum Bewertungsbericht</a>
@@SITE_HEADER@@
<main>
  <header class="page-header">
    <div class="container">
      <p class="eyebrow">Bewertungsbericht · Englisch</p>
      <p class="report-title">{label}</p>
      <a class="back btn secondary compact" href="{back}">Zurück zu {label} im Katalog</a>
    </div>
  </header>
  <div class="container report-container">
    <article id="report" class="report-body panel" lang="en">{body}</article>
  </div>
</main>
@@SITE_FOOTER@@
</body>
</html>
''', prefix), encoding="utf-8",
    )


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
    report_sources = {key: value["report"] for key, value in assessments.items()}
    for key, record in assessments.items():
        record["report"] = Path(report_sources[key]).with_suffix(".html").as_posix()
    data = {"domains": taxonomy["domains"], "taxonomyStage": taxonomy["stage"],
            "tools": tools, "assessments": assessments, "radar": radar}
    template = (ROOT / "explorer/index.html").read_text()
    output.mkdir(parents=True, exist_ok=False)
    (output / "index.html").write_text(
        site_frame(template, catalogue=True).replace("@@PUBLIC_RECORDS@@", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")),
        encoding="utf-8",
    )
    contact = output / "kontakt" / "index.html"
    contact.parent.mkdir()
    contact_template = (ROOT / "explorer/contact.html").read_text(encoding="utf-8")
    contact.write_text(site_frame(contact_template, "../"), encoding="utf-8")
    form_template = (ROOT / "explorer/contact-form.html").read_text(encoding="utf-8")
    contact.with_name("formular.html").write_text(site_frame(form_template), encoding="utf-8")
    for name in ("app.js", "style.css", "abamix-logo.svg", "forms.js", "forms.css"):
        shutil.copyfile(ROOT / "explorer" / name, output / name)
    shutil.copytree(ROOT / "explorer/fonts", output / "fonts")
    reports = set(report_sources.values())
    legacy_phoenix = "assessments/AI-021/arize-phoenix-assessment-v1.0.md"
    if (ROOT / legacy_phoenix).is_file():
        reports.add(legacy_phoenix)
    for name in sorted(reports):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    names_by_id = {tool["id"]: tool["name"] for tool in tools}
    for key, record in assessments.items():
        write_reading_view(output, report_sources[key], key, names_by_id[record["tool_id"]])
    shutil.copyfile(ROOT / "LICENSE", output / "LICENSE")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for static hosting")
    build(parser.parse_args().output)
