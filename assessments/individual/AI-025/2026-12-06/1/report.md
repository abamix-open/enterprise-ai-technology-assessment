# UiPath assessment

## Executive Summary

**Assess**, medium confidence.
Assess in D06. Trial needs control of persistent writes and measured operating value.

Assessment AS-AI-025-20261206-D2 · 2026-12-06 · Automation Cloud Orchestrator candidate Robot and runtime versions unverified · Hosted orchestration of one unattended test robot · Operating geography unverified

Scope is one unattended robot in an isolated Automation Cloud folder [AI-025-S01, AI-025-S02].

## 1. General information

Scope is one unattended robot in an isolated Automation Cloud folder [AI-025-S01, AI-025-S02].

Evidence: AI-025-S01, AI-025-S02

## 2. Business value and objectives

Use a manual checklist and reconciliation script as references for elapsed time, exception handling and output correctness.

## 3. Features and capabilities

Orchestrator coordinates robot identity, runtime and job assets. Use synthetic data with a disposable target [AI-025-S01].

Evidence: AI-025-S01

## 4. SWOT analysis

Central job tracking can support operation. Runtime capacity and process maintenance can offset time savings.

## 5. Technology maturity and roadmap

Pin the robot and activity package versions and confirm support and entitlement.

## 6. Production readiness and scalability

Measure job pickup, execution and operator recovery. Check interruption and deduplication scenarios.

## 7. Security and data privacy

Validate robot and operator separation, credential scope and audit visibility [AI-025-S02].

Evidence: AI-025-S02

## 8. Bias, fairness and ethics

Route mismatches to human review with no downstream decision or real transaction.

## 9. Technology radar placement

Assess in D06. Trial needs control of persistent writes and measured operating value.

## Limitations

- Desk assessment based on provider documentation. No runtime, tenant or operating outcome was tested.
- Documented robot settings do not establish least privilege, retry safety or audit completeness in an actual tenant.

## Source register

- **AI-025-S01** UiPath, [How is unattended automation performed](https://docs.uipath.com/orchestrator/automation-cloud/latest/user-guide/how-is-unattended-automation-performed); Not recorded; accessed 2026-12-06. G3, Provider. UiPath documents orchestration with folder-scoped machine templates, robot identities and a licensed runtime. Limitations: Tenant entitlement, performance and local security setup remain unverified.
- **AI-025-S02** UiPath, [Managing robots in modern folders](https://docs.uipath.com/orchestrator/automation-cloud/latest/user-guide/managing-robots-modern-folders); Not recorded; accessed 2026-12-06. G3, Provider. UiPath documents robot resource and account management through modern folders. Limitations: Folder configuration alone does not establish target-system access boundaries.
