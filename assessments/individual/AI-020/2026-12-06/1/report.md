# Weights & Biases Models assessment

## Executive Summary

**Assess**, medium confidence.
Assess in D03 pending parity, control and portability evidence against the local MLflow reference.

Assessment AS-AI-020-20261206-D2 · 2026-12-06 · Managed W&B Models candidate SDK and build unverified · Hosted experiment tracking and artifacts · Operating geography unverified

Scope covers managed W&B Models runs and Artifacts. Weave and hosting alternatives are separate decisions [AI-020-S01, AI-020-S02].

## 1. General information

Scope covers managed W&B Models runs and Artifacts. Weave and hosting alternatives are separate decisions [AI-020-S01, AI-020-S02].

Evidence: AI-020-S01, AI-020-S02

## 2. Business value and objectives

Repeat the Phase 4 MLflow-style reference with identical synthetic runs. Compare traceable lineage, setup effort and recovery.

## 3. Features and capabilities

Log parameters and metrics, version synthetic inputs and outputs, and resolve a recorded model back to its dataset [AI-020-S01].

Evidence: AI-020-S01

## 4. SWOT analysis

Managed tooling can reduce infrastructure work. SDK and hosted artifact dependencies can raise exit cost.

## 5. Technology maturity and roadmap

Pin SDK and selected tenant features. Verify quota, documented limits and support for the intended plan.

## 6. Production readiness and scalability

Exercise transient disconnection, resumed logging and artifact verification. Record duplicates and unexpected loss.

## 7. Security and data privacy

Measure outbound traffic and identity boundaries. Exclude customer content and secrets from metrics, files and configuration [AI-020-S02].

Evidence: AI-020-S02

## 8. Bias, fairness and ethics

Tracking supports an audit trail. The workflow must separately preserve subgroup measures, test-set definitions and reviewer conclusions.

## 9. Technology radar placement

Assess in D03 pending parity, control and portability evidence against the local MLflow reference.

## Limitations

- Desk assessment based on provider documentation. No runtime, tenant or operating outcome was tested.
- Documented artifact lineage does not establish recovery, export completeness, isolation or retention for an actual tenant.

## Source register

- **AI-020-S01** CoreWeave, [Artifacts overview](https://docs.coreweave.com/products/wandb/artifacts); Not recorded; accessed 2026-12-06. G3, Provider. W&B Artifacts versions run inputs and outputs, and W&B runs can record metrics and metadata. Limitations: Product documentation provides examples without tenant-specific operating or migration measurements.
- **AI-020-S02** Weights & Biases, [Support for W&B Models](https://docs.wandb.ai/support); Not recorded; accessed 2026-12-06. G3, Provider. The provider describes SDK run creation and offline metrics capture for later synchronization. Limitations: The documented default and offline behavior need confirmation for the selected SDK and endpoint.
