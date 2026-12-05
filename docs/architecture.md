# Public architecture

The [public contracts](data-dictionary.md) govern data exchange. Per-tool JSON files are canonical identities, and their sorted IDs form the derived index. An immutable structured snapshot governs published findings. Reports and radar views are generated or reconciled against the corresponding structured record. The existing Phoenix report is an identified pre-contract artifact.

Future individual snapshots use `assessments/individual/<tool-id>/<YYYY-MM-DD>/<revision>/` with manifest.json, assessment.json, evidence.json, report.md and review-summary.md. Comparative records use their own stable ID and cite the exact snapshots or shared scenario. Comparative schema design is deferred. Public tooling runs from this repository and its declared dependencies.

Before inclusion, stage only explicitly cleared files. Review manifests, approval, paths, hashes, evidence rights, claims and the exact diff. Inspect generated artifacts as well. If the boundary cannot be verified, withhold the bundle. Advisory approval and permission to release remain separate.

Each installed manifest that includes the catalogue index binds the bytes under its own release ID. The [historical index convention](data-dictionary.md#historical-catalogue-indexes) lets the live index evolve independently of prior manifest digests.
