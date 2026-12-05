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
