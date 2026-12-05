# Public foundation check record

**Date** 2026-12-05 · **Reviewer** Producing AI assistant · **Independence** Preparatory self-review · **Disposition** Local review candidate

| ID | Expected | Observed and evidence | Status and follow-up |
|---|---|---|---|
| PU01 | Correct local root, remote, visibility and writable workspace | Git identity matched and a reversible write succeeded. Authenticated public visibility was confirmed during repository preflight. Existing files are byte-identical to HEAD. | Pass. Recheck destination before any release. |
| PU02 | Documentation explains scope, maturity, data, contributions and limitations | [README](../README.md), [contribution guide](../CONTRIBUTING.md) and [correction policy](correction-policy.md) describe actual state. | Pass. |
| PU03 | Target directories have clear roles and materialized content | [Repository map](repository-map.md) covers current and deferred areas. | Pass. |
| PU04 | Public methodology covers report structure, ratings and evidence | [Assessment standard](../methodology/assessment-standard.md), [evidence standard](../methodology/evidence-standard.md), [rating interpretation](../methodology/rating-interpretation.md) and [radar rules](../methodology/radar-placement-rules.md) present. | Pass. |
| PU05 | Schema and positive/negative fixtures validate as expected | Seven Draft 2020-12 contracts loaded. The public index and synthetic bundle validated. Twelve tests passed. | Pass. No earlier public contract exists for compatibility execution. |
| PU06 | Approved identities only and no inferred placements | [Structured index](../catalogue/index.json) is empty. The existing Phoenix report is preserved. Synthetic fixtures are outside the index. | Pass. Await approved import. |
| PU07 | Snapshot revisions, evidence and manifest authority documented | [Architecture](architecture.md), [data dictionary](data-dictionary.md) and [correction policy](correction-policy.md) explain ownership, reconciliation and release review. | Pass. Existing Phoenix predates the structured contract. |
| PU08 | Public use and validation are self-contained | Validator and tests completed using checkout files and pinned libraries. CI uses read-only contents access. | Local pass. GitHub-hosted CI and clean-environment dependency installation were not executed. |
| PU09 | Exact proposed scope inspected for restricted dependencies or content | Listed all proposed files, checked relative references, inspected content and scanned for private paths, known internal references and credential markers. | Preparatory pass. Human review of any exact release bundle remains required. |
| PU10 | License preserved and verified attribution only | CC0 is byte-identical. Citation metadata, named maintainers and confidential contacts remain open. No CODEOWNERS. | Pass with recorded open items. |
| PU11 | Actual checks and limits recorded, with no external publication | Local commands and results below. HEAD unchanged and index empty. | Pass. Foundation remains uncommitted. |

## Commands and results

- `python scripts/validation/validate.py --bundle tests/fixtures/valid-bundle.json` passed using Python 3.14 and the pinned dependency versions.
- `python -m unittest discover -s tests/schemas -v` passed all 12 tests, including malformed records, duplicate IDs and JSON keys, dangling evidence, discovery-only radar, unsupported versions, and staged paths and digests.
- `git diff --check` passed. A separate Python check covered the proposed untracked files for whitespace, relative links and selected disclosure patterns, parsed the YAML, and compared the existing license, Git attributes and Phoenix report against HEAD.
- The GitHub Actions definition was inspected locally. Its Python 3.12 job and fresh dependency installation remain unverified on a hosted runner.

Catalogue imports, a structured Phoenix release and radar entries require an approved public projection. The project citation version must be confirmed before adding CITATION.cff.

## 2026-12-05 — Phoenix integration and CI follow-up

The owner approved Phoenix for local integration. The live catalogue now contains AI-021, the versioned assessment, ten evidence records, the Assess radar entry, and the local approval manifest. The checks above describe the original foundation baseline.

- The CI command validates the installed catalogue and the synthetic bundle. The installed checks cover snapshot, evidence, optional criteria, and radar records, cross-references, and manifest path and SHA-256 integrity.
- All 13 tests passed locally. The end-to-end regression confirms that the CI command rejects a malformed installed assessment, unresolved installed evidence, a malformed installed radar record, and a changed installed report hash.
- The seven Phoenix payload digests matched, and the original published report, license, and Git attributes remained byte-for-byte unchanged.
- Hosted CI and a fresh Python 3.12 dependency installation remain unverified. External release of the exact diff and relevant rights clearance remain pending.
