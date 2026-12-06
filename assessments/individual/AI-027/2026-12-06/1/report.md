# AnythingLLM assessment

## Executive Summary

**Assess**, medium confidence.
Assess, medium confidence for further investigation. Pin the deployment and components, confirm rights and role controls, then run isolated synthetic workspace and restore tests. Review on image, model, storage or permission changes.

Assessment AS-AI-027-20261206-D1 · 2026-12-06 · Docker multi-user candidate Image and build unverified · Self-hosted Docker evaluation · Operating geography unverified

Assess Mintplex Labs AnythingLLM in candidate self-hosted Docker multi-user mode. Scope excludes hosted editions and external agents. Installed image, component licenses, model terms and operating geography must be verified before deployment. [AI-027-S01, AI-027-S02, AI-027-S03]

## 1. General information

Assess Mintplex Labs AnythingLLM in candidate self-hosted Docker multi-user mode. Scope excludes hosted editions and external agents. Installed image, component licenses, model terms and operating geography must be verified before deployment. [AI-027-S01, AI-027-S02, AI-027-S03]

Evidence: AI-027-S01, AI-027-S02, AI-027-S03

## 2. Business value and objectives

Compare an authorized synthetic corpus against shared file search with manual citation. Measure correct attributable answers, refusals where evidence is absent, time to answer and operator effort. Knowledge owner resolves convenience versus segregation; platform operations owns backups, Security owns role isolation, and document owners and readers validate rights and usability.

## 3. Features and capabilities

Provider documents Docker deployment, per-user permissions and local model/vector storage options. Validate chosen provider, embedding and persistence settings. Separate document retrieval from tool or agent execution. [AI-027-S01, AI-027-S02, AI-027-S03]

Evidence: AI-027-S01, AI-027-S02, AI-027-S03

## 4. SWOT analysis

Strength: configurable self-hosted architecture. Weakness: more components to operate and version together. Opportunity: bounded Q&A over a team corpus. Threat: incorrect workspace assignments or provider settings could expand the data boundary. [AI-027-S02, AI-027-S03]

Evidence: AI-027-S02, AI-027-S03

## 5. Technology maturity and roadmap

Target maturity remains U. Docker support is documented, but pinned image lifecycle, upgrade behavior, support expectations and compatibility across selected inference/storage components remain unverified. [AI-027-S01, AI-027-S03]

Evidence: AI-027-S01, AI-027-S03

## 6. Production readiness and scalability

Test ingest, citation coverage, upload limits, concurrency, backup/restore, delete-to-reindex behavior and fallback manual lookup. Measure operational cost by compute, storage, backup and administrator effort. No deployment or runtime measurements performed.

## 7. Security and data privacy

Map documents, embeddings, prompts, model output and backups. Verify network egress, storage encryption, backup scope, auditability, workspace role boundaries and deletion across derived stores. Local configuration is an option, not proof of isolation. Resolve rights and lawful basis before using client data. [AI-027-S02, AI-027-S03]

Evidence: AI-027-S02, AI-027-S03

## 8. Bias, fairness and ethics

Test unsupported-question abstention and citation accuracy. Compare performance across in-scope languages and document layouts. Keep consequential decisions with reviewers and disable agent actions for the scoped assessment.

## 9. Technology radar placement

Assess, medium confidence for further investigation. Pin the deployment and components, confirm rights and role controls, then run isolated synthetic workspace and restore tests. Review on image, model, storage or permission changes.

## Limitations

- Desk assessment based on provider documentation. No runtime, tenant or operating outcome was tested.
- Role definitions describe the Docker configuration. Effective role isolation, hosted model traffic and restoration remain unverified.

## Source register

- **AI-027-S01** Mintplex Labs, [AnythingLLM Docker installation](https://docs.anythingllm.com/installation-docker/overview); Not recorded; accessed 2026-12-06. G3, Provider. Describes supported Docker installation path. Limitations: Documentary evidence only. No account or environment verification.
- **AI-027-S02** Mintplex Labs, [Security and access](https://github.com/Mintplex-Labs/anythingllm-docs/blob/main/pages/features/security-and-access.mdx); Not recorded; accessed 2026-12-06. G3, Provider. Documents Docker multi-user mode and per-user permissions. Limitations: Documentary evidence only. No account or environment verification.
- **AI-027-S03** Mintplex Labs, [Docker usage guide](https://github.com/Mintplex-Labs/anything-llm/blob/master/docker/HOW_TO_USE_DOCKER.md?plain=1); Not recorded; accessed 2026-12-06. G3, Provider. Describes container persistence plus local model and vector storage options. Limitations: Documentary evidence only. No account or environment verification.
