# Public data dictionary

Contracts use JSON Schema Draft 2020-12. The interface version is **1.0.0**. Schema identifiers include that version. A versioned bundle carries its taxonomy and lists tools, assessments, evidence, criteria, radar entries and manifests for offline verification.

| Entity | Contract and identity |
|---|---|
| Technology | [Tool](../schemas/tool.schema.json). Stable tool ID, lifecycle, aliases, category IDs, and explicit URL status. |
| Domains | [Taxonomy](../schemas/taxonomy.schema.json). Version, candidate/approved stage, stable IDs and inclusion/exclusion boundaries. |
| Assessment | [Assessment](../schemas/assessment.schema.json). Immutable snapshot ID, scope, nine sections, limitations, confidence, decision and evidence references. |
| Evidence | [Evidence](../schemas/evidence.schema.json). Source ID, public link, dates, source quality, independence, claims and limitations. |
| Criterion | [Criterion](../schemas/criterion.schema.json). Criterion-result ID, parent assessment, indicator/unit, threshold or absence, observation/gap and evidence. |
| Radar | [Radar entry](../schemas/radar-entry.schema.json). Placement linked to a matching assessment, with reasons and review information. |
| Release | [Manifest](../schemas/publication-manifest.schema.json). Exact relative paths and SHA-256 digests, public-safe review and approval reference. |

The index contains schema_version and a sorted array of tool IDs. Canonical tool files must match the IDs in the index. Bundle validation enforces schema and methodology version compatibility and exact taxonomy version references. Unsupported versions are rejected. Publish incompatible changes under a new major version, document migrations, and retain prior snapshots and fixtures. No earlier public contract version exists for a backwards-compatibility execution test.

### Historical catalogue indexes

The live `catalogue/index.json` must match the sorted IDs of current canonical tool records. For each installed manifest that lists that path, retain the exact release-time index bytes at `catalogue/history/<release-id>/index.json`. The installed validator compares the manifest digest to that archived file. Missing or altered archives fail validation. Other manifest paths retain their installed-file checks.

During exact-payload staging, the manifest still verifies the candidate's `catalogue/index.json` directly. Preserve those same bytes under the new release ID when assembling the installed catalogue and include the archive in the exact diff for approval. The existing Phoenix manifest is unchanged and supplies the expected digest for its archive.
