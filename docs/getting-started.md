# Getting started

Start with the [public index](../catalogue/index.json) or the [published Phoenix report](../assessments/AI-021/arize-phoenix-assessment-v1.0.md). The [synthetic example](../examples/synthetic-assessment.md) illustrates the structured interface.

From the repository root with Python 3.12 or later and pip:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/validation/requirements.txt
python scripts/validation/validate.py --bundle tests/fixtures/valid-bundle.json
python -m unittest discover -s tests/schemas -v
```

Dependency installation uses a configured package source. Validation itself uses repository files and performs no network requests. Validate an authorized candidate with `--bundle`. Use `--staging` with a bundle containing one manifest to verify exact staged paths and digests. The validator checks structure and references. Review rights, claims, disclosure and approval separately.

## Build the static Explorer

After installing the pinned validation dependencies, run:

```sh
python scripts/generation/build_explorer.py dist/explorer
python -m http.server 8000 --bind 127.0.0.1 --directory dist/explorer
```

Open `http://127.0.0.1:8000/`. The builder expects a new output directory. It validates the installed public catalogue before rendering and copies only versioned reports linked by the structured records and the existing Phoenix report. Serve the generated directory at a static site's root or under a path prefix. The bundle requires no API or CDN. This build command performs no deployment.

The Explorer shares search, domain and recommendation filters between browse results and the technology radar. Published radar points link to their exact assessment cards. Use the radar's text list on narrow screens or when points are too close to select individually. Tools without an approved radar entry can still appear in browse results.

The Version 1.0 Explorer supports a browse → evidence → compare journey. Expand a card to read its evidence and conditions for Trial. Open its styled reading view or add the assessment directly to comparison. The reading view links back to the same catalogue card. Original Markdown reports are still included in the static build.
