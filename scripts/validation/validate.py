"""Validate the public catalogue and explicitly supplied bundles without network access."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_VERSION = "1.0.0"
METHODOLOGY_VERSION = "1.0.0"
COLLECTIONS = {
    "tools": "tool",
    "assessments": "assessment",
    "evidence": "evidence",
    "criteria": "criterion",
    "radar": "radar-entry",
    "manifests": "publication-manifest",
}


def read_json(path):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON property: {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validators():
    result = {}
    for path in sorted((ROOT / "schemas").glob("*.schema.json")):
        schema = read_json(path)
        Draft202012Validator.check_schema(schema)
        result[path.name.removesuffix(".schema.json")] = Draft202012Validator(
            schema, format_checker=FormatChecker()
        )
    require(set(result) == {"taxonomy", *COLLECTIONS.values()}, "Unexpected schema set")
    return result


def indexed(records, schema, label):
    require(isinstance(records, list), f"{label} must be an array")
    result = {}
    for record in records:
        schema.validate(record)
        record_id = record["id"]
        require(record_id not in result, f"Duplicate {label} ID: {record_id}")
        result[record_id] = record
    return result


def validate_versions(record, taxonomy_version):
    for field, expected in (
        ("schema_version", SCHEMA_VERSION),
        ("taxonomy_version", taxonomy_version),
        ("methodology_version", METHODOLOGY_VERSION),
    ):
        require(record[field] == expected, f"{record['id']}: unsupported {field}")


def validate_bundle(bundle, schemas):
    require(isinstance(bundle, dict) and set(bundle) == {"taxonomy", *COLLECTIONS},
            "Unexpected or missing bundle fields")
    taxonomy = bundle["taxonomy"]
    schemas["taxonomy"].validate(taxonomy)
    domains = {domain["id"] for domain in taxonomy["domains"]}
    require(len(domains) == len(taxonomy["domains"]), "Duplicate domain ID")
    records = {
        key: indexed(bundle[key], schemas[schema], key)
        for key, schema in COLLECTIONS.items()
    }
    tools, assessments, evidence, criteria, radar, manifests = (
        records[key] for key in COLLECTIONS
    )
    for tool in tools.values():
        require(set(tool["category_ids"]) <= domains, f"{tool['id']}: unknown domain")

    for assessment_id, assessment in assessments.items():
        validate_versions(assessment, taxonomy["version"])
        require(assessment["tool_id"] in tools, f"{assessment_id}: unknown tool")
        seen = {assessment_id}
        predecessor_id = assessment.get("predecessor_id")
        while predecessor_id:
            require(predecessor_id not in seen, f"{assessment_id}: cyclic predecessor")
            seen.add(predecessor_id)
            predecessor = assessments.get(predecessor_id)
            require(predecessor and predecessor["tool_id"] == assessment["tool_id"],
                    f"{assessment_id}: absent or mismatched predecessor")
            predecessor_id = predecessor.get("predecessor_id")
        scope_evidence = set(assessment["evidence_ids"])
        require(scope_evidence <= evidence.keys(), f"{assessment_id}: unknown evidence")
        require(set(assessment["criterion_ids"]) ==
                {key for key, entry in criteria.items() if entry["assessment_id"] == assessment_id},
                f"{assessment_id}: criterion references do not match owned records")
        for section in assessment["sections"].values():
            require(set(section["evidence_ids"]) <= scope_evidence,
                    f"{assessment_id}: section evidence outside assessment")

    for criterion_id, criterion in criteria.items():
        assessment = assessments.get(criterion["assessment_id"])
        require(assessment is not None, f"{criterion_id}: unknown assessment")
        require(set(criterion["evidence_ids"]) <= set(assessment["evidence_ids"]),
                f"{criterion_id}: evidence outside assessment")

    radar_assessments = set()
    for entry in radar.values():
        assessment = assessments.get(entry["assessment_id"])
        require(assessment and assessment["tool_id"] == entry["tool_id"],
                f"{entry['id']}: radar requires a matching assessment")
        require(entry["assessment_id"] not in radar_assessments,
                f"{entry['id']}: duplicate radar placement for assessment")
        radar_assessments.add(entry["assessment_id"])
        require(entry["category_id"] in tools[entry["tool_id"]]["category_ids"],
                f"{entry['id']}: category is outside tool domains")
        require(entry["ring"] == assessment["recommendation"],
                f"{entry['id']}: ring differs from assessment")
        require(entry["date"] >= assessment["date"] and entry["next_review"] >= entry["date"],
                f"{entry['id']}: invalid date order")

    for manifest in manifests.values():
        validate_versions(manifest, taxonomy["version"])
        paths = {entry["path"] for entry in manifest["files"]}
        require(len(paths) == len(manifest["files"]), f"{manifest['id']}: duplicate path")


def check_staging(manifest, staging_root):
    root = staging_root.resolve(strict=True)
    require(root.is_dir(), "Staging path must be a directory")
    files = {}
    for path in root.rglob("*"):
        require(not path.is_symlink(), "Staging contains a symlink")
        if path.is_file():
            files[path.relative_to(root).as_posix()] = path
        else:
            require(path.is_dir(), "Staging contains a special file")
    approved = {entry["path"]: entry["sha256"] for entry in manifest["files"]}
    require(all(".." not in PurePosixPath(path).parts for path in approved),
            "Invalid manifest path")
    require(files.keys() == approved.keys(), "Staging paths differ from manifest")
    for name, path in files.items():
        require(hashlib.sha256(path.read_bytes()).hexdigest() == approved[name],
                f"Digest mismatch: {name}")


def validate_catalogue(schemas, root=ROOT):
    taxonomy = read_json(root / "taxonomy" / "technology-taxonomy.json")
    index = read_json(root / "catalogue" / "index.json")
    require(isinstance(index, dict) and set(index) == {"schema_version", "tools"}
            and index["schema_version"] == SCHEMA_VERSION, "Invalid catalogue index")
    bundle = {key: [] for key in COLLECTIONS}
    bundle["taxonomy"] = taxonomy
    directory = root / "catalogue" / "tools"
    bundle["tools"] = [read_json(path) for path in sorted(directory.glob("*.json"))]
    bundle["radar"] = [read_json(path) for path in sorted((root / "radar").glob("*.json"))]

    snapshot_files = ("assessment.json", "evidence.json", "criteria.json", "manifest.json")
    snapshots = sorted({
        path.parent
        for name in snapshot_files
        for path in (root / "assessments").rglob(name)
    })
    for snapshot in snapshots:
        assessment = read_json(snapshot / "assessment.json")
        manifest = read_json(snapshot / "manifest.json")
        evidence = read_json(snapshot / "evidence.json")
        require(isinstance(evidence, list), f"{snapshot}: evidence must be an array")
        bundle["assessments"].append(assessment)
        bundle["manifests"].append(manifest)
        bundle["evidence"].extend(evidence)
        criteria_path = snapshot / "criteria.json"
        if criteria_path.exists():
            criteria = read_json(criteria_path)
            require(isinstance(criteria, list), f"{snapshot}: criteria must be an array")
            bundle["criteria"].extend(criteria)

    validate_bundle(bundle, schemas)
    require(index["tools"] == sorted(tool["id"] for tool in bundle["tools"]),
            "Index must contain the sorted canonical tool IDs")

    resolved_root = root.resolve()
    for snapshot, manifest in zip(snapshots, bundle["manifests"]):
        required_paths = {
            path.relative_to(root).as_posix()
            for path in snapshot.iterdir()
            if path.name != "manifest.json"
        }
        required_paths.update(
            (snapshot / name).relative_to(root).as_posix()
            for name in ("report.md", "review-summary.md")
        )
        approved_paths = {entry["path"] for entry in manifest["files"]}
        require(required_paths <= approved_paths, f"{snapshot}: unlisted snapshot file")
        for entry in manifest["files"]:
            name = entry["path"]
            # The live index is validated above against the canonical tool records.
            # A release manifest binds the index as it existed for that release.
            recorded_path = (
                f"catalogue/history/{manifest['id']}/index.json"
                if name == "catalogue/index.json" else name
            )
            path = root / recorded_path
            require(path.is_file() and path.resolve() == resolved_root / recorded_path,
                    f"Missing or invalid installed manifest file: {recorded_path}")
            require(hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"],
                    f"Digest mismatch: {recorded_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, help="Validate a JSON bundle")
    parser.add_argument("--staging", type=Path, help="Compare a staging directory with its bundle manifest")
    args = parser.parse_args()
    if args.staging and not args.bundle:
        parser.error("--staging requires --bundle")
    try:
        schemas = validators()
        validate_catalogue(schemas)
        if args.bundle:
            bundle = read_json(args.bundle)
            validate_bundle(bundle, schemas)
            if args.staging:
                require(len(bundle["manifests"]) == 1, "Staging requires exactly one manifest")
                check_staging(bundle["manifests"][0], args.staging)
    except (OSError, ValueError, ValidationError) as error:
        parser.exit(1, f"Validation failed: {error}\n")
    print("Public schemas and catalogue validated" + (" with bundle" if args.bundle else ""))


if __name__ == "__main__":
    main()
