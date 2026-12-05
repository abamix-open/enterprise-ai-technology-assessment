# Arize Phoenix exploratory enterprise assessment

**Catalogue ID** AI-021 · **Report version** 1.0 · **Evidence cutoff** 2026-12-05 · **Status** Approved for publication

## Executive Summary

**Recommendation — Assess, with medium confidence.** Shortlist self-hosted Arize Phoenix server v22.0.1 for tracing and offline evaluation of one internal retrieval-augmented generation (RAG) application. Public release and technical records support a plausible fit for OpenTelemetry ingestion, trace inspection, and evaluation workflows. Their operational benefit, data isolation, and reliability in the proposed environment remain unmeasured. [S01–S06]

The assumed context is a German enterprise running one single-team pre-production deployment in its own EU environment, using containers and PostgreSQL. Begin with synthetic, non-personal, rights-cleared content. Security and platform owners should first define the approved data flow, identity boundary, egress policy, deletion requirements and operating owner. Keep hosted judges, playground calls to external models, and optional remote execution outside the trial scope. Approval should depend on version and security review, approved controls and measurable exit criteria. Live or client-derived traces require separate review of lawful basis, retention and deletion, processor and transfer arrangements where applicable, and rights to the underlying data and outputs. Human adjudication is required for consequential evaluation findings. [S04–S05, S07–S09]

The **proposed decision owner** is the enterprise application or platform sponsor. This generic assessment assigns no named enterprise decision owner.

## 1. General information

| Field | Finding |
|---|---|
| Product and ownership | Arize Phoenix, developed by Arize AI with project contributors. Official documentation is [Phoenix documentation](https://arize.com/docs/phoenix/). Category: platforms and infrastructure, specifically LLM observability and evaluation. [S01] |
| Edition and version | Self-hosted Phoenix server v22.0.1, published 2026-11-21 in the inspected release record. This is the assessed reference release. Confirm artifact digest, dependencies and current advisories before a trial. [S02] |
| Deployment and availability | Publicly distributed release. Arize documents local CLI, containers and Kubernetes/Helm. Assessed configuration is customer-operated containers with PostgreSQL in an EU environment assumed for the scenario. Capacity, exact hosting region and vendor support coverage there are unknown. Arize AX is outside scope. [S01–S04] |
| Licensing | The tagged server uses Elastic License 2.0. Arize documents zero software license fees for internal self-hosting as accessed 2026-12-05. ELv2 restricts providing third parties hosted or managed access to a substantial set of features. Procurement should check the actual operating model and separately pinned component licenses. [S03–S04] |

## 2. Business value and objectives

Assumed baseline: application logs and existing telemetry, plus manual review of representative RAG responses. Baseline adequacy, task volume and troubleshooting time are unknown. The value hypothesis is faster diagnosis of retrieval and generation failures and more repeatable regression review. The benefit depends on trace completeness, realistic labelled cases, staff adoption, and a rubric that reviewers can apply consistently. Measure task time and diagnostic accuracy together. No financial or productivity outcome was measured.

| Option | Trade-off and decision condition |
|---|---|
| Retain baseline | Avoids an additional service and associated data copies. Prefer it if existing telemetry and review already meet approved goals. |
| Assess Phoenix | A dedicated trace and evaluation workflow may reduce manual correlation. It adds infrastructure, retention and access obligations. Move to a trial only after the conditions in section 9 are met. |
| Defer | Appropriate if the application has too little evaluation volume, no accountable operator, or insufficient capacity to address evidence gaps. |

Business owners own the value threshold. Architecture owns instrumentation fit, Operations owns uptime and recovery, Data/AI owns rubric quality, Security and Privacy own controls, and Procurement/Finance owns license and cost review. Affected users include engineers using the interface and staff whose interactions could appear in future traces. A material conflict is diagnostic detail versus data minimization. Keep payload capture to the minimum approved fields and have Security/Privacy and the workflow owner adjudicate any request to expand it.

## 3. Features and capabilities

Documented capability describes public product evidence. Vendor documentation is rolling except where tagged, so confirm the exact pinned image and client/provider combination before relying on any feature.

| Capability | Evidence and availability | Scenario limits |
|---|---|---|
| Trace ingestion and inspection | Publicly documented OpenTelemetry/OpenInference tracing with OTLP endpoints and trace visualization. [S01, S05–S06] | Test HTTP/protobuf or gRPC end to end through the approved ingress. Framework/version coverage, sampling, trace correlation and overhead are unverified. |
| Offline evaluation | Vendor documents response and retrieval evaluations and an evaluator library. [S01] | Pin evaluator version, rubric and model. This scope starts with human and deterministic checks. Any judge endpoint and data path require approval. |
| Datasets and experiments | Vendor documents datasets and experiment runs for repeated evaluation. [S01] | Verify import, export, annotations, provenance and deletion using the evaluated versions. |
| Integration and deployment | Vendor documents API clients, container images, Helm, identity, trace retention and PostgreSQL. [S01, S04–S05] | Local infrastructure, regional dependencies, identity mapping and exact API compatibility remain unverified. |
| Preview and announced functionality | Rolling configuration documentation labels the remote MCP server beta. It is omitted from the scenario. No announced capability supports the decision. [S05] | Verify availability and disable unused endpoints in the target version. |

## 4. SWOT analysis

| Factor | Evidence and implication |
|---|---|
| Strength | Documented OTLP ingestion, tracing and evaluation in one product make a bounded workflow plausible. Test whether the resulting trace explains the actual failure cases. [S01, S05–S06] |
| Weakness | Customer-operated storage and retention require platform effort and ownership. Evaluate upgrade, backup and recovery costs before expanding use. [S04–S05, S10] |
| Opportunity | Analyst hypothesis: pair trace inspection with a stable regression dataset to speed qualification of RAG changes. Require a timed baseline comparison and human labels before crediting savings. [S01] |
| Threat | Analyst judgment: detailed traces, derived datasets and optional provider calls can widen exposure. Judge bias can distort regression decisions. These risks constrain data capture and acceptance criteria. [S01, S05, S07–S08] |

## 5. Technology maturity and roadmap

**Maturity 3/5, medium confidence**, applying the brief’s limited-scope anchor to the public distribution and documented tracing/evaluation workflow. The release record shows v22.0.0 on 2026-11-20 with a migration notice and v22.0.1 on 2026-11-21 with a server fix. Documented packages, integrations and deployment options support a deployable tool and an active maintenance signal. The record establishes neither local operating quality nor a guaranteed support window. [S01–S02, S04]

**Contextual production readiness U**, with high confidence that decision evidence is missing. Release provenance is available, while sustained load, recovery, security configuration and operational ownership remain unverified. Escalation SLA, security patch commitments, long-term support and a dated roadmap for desired controls are unknown. No roadmap dependency is assumed. The decision changes if required support or access segregation cannot be demonstrated.

## 6. Production readiness and scalability

Proposed flow: instrumented RAG service → approved collector or authenticated Phoenix ingest → EU PostgreSQL → restricted analyst interface. Add an evaluation runner with explicit network and data boundaries. Arize documents PostgreSQL deployment and metrics configuration. OTLP reduces instrumentation coupling, while dataset, annotation and experiment portability need validation. [S01, S04–S06, S10]

Before production consideration, test normal and peak ingest, dropped spans, storage growth, query latency, application overhead, outage recovery and read/write authorization. Define throughput in spans/second, query latency in milliseconds, recovery target in hours, and recovery point in minutes with the platform owner. Version-pin the server, instrumentation and evaluator packages. Rehearse restoring a pre-upgrade snapshot in isolation, reverting exporters to the baseline, and exporting traces and evaluation artifacts before exit. A credible workload ceiling, availability objective and recovery evidence are currently unknown.

Cost model: annualized setup and integration plus compute, database, backups, networking, upgrades, security review, monitoring, training, operational support, evaluator usage and exit work. Track annual EUR and EUR per accepted diagnostic or evaluation task. Estimate low/base/high scenarios by varying trace volume, payload size, retention, evaluator calls and operator time; capacity and local unit costs are unknown, so no numerical TCO or savings estimate is supportable.

## 7. Security and data privacy

| Area | Evidence and decision gap |
|---|---|
| Data and jurisdiction | Map span fields, prompts, outputs, retrieved text, identifiers, logs, backups, exports, reviewer access and optional provider traffic. EU hosting is an assumption. Verify actual primary and backup regions, support access, and any extra-EU path. [S01, S04–S05, S08] |
| Retention and deletion | Rolling documentation describes configurable trace retention with an indefinite default when no period is configured. Verify v22.0.1 behavior and separately test deletion of dataset copies, exports, backups and other derived artifacts according to approved policy. [S05] |
| Access and audit | Documented authentication and roles support initial design. Verify per-project visibility and service credentials, authorization for export and delete, audit event coverage, attribution and protected log retention. Use one isolated team boundary until proven. [S04–S05, S10] |
| Encryption and egress | Verify TLS through ingress and database hops, encryption at rest and in backups, and credential custody. Documentation describes analytics and optional integrations. Verify telemetry state and deny-by-default egress in the actual deployment, including optional model or execution features. [S04–S05] |
| Model training and contracts | No vendor-hosted evaluator is assumed. Training use, retention, processor roles, DPA terms and subprocessors for any future external provider are unknown. Before enabling one, obtain use-specific evidence of terms, processing geography and controls. [S05, S08] |
| Lawful basis and IP | Before using personal or client data, the responsible organization should establish purpose and lawful basis, assess processor terms and transfers where relevant, and determine whether a DPIA is required. Confirm rights to collect, copy, retain and reuse prompts, documents and outputs. No compliance determination or AI Act classification is made. Assess the concrete application, intended purpose and operator role. [S08–S09] |

## 8. Bias, fairness and ethics

Intended use is engineering diagnosis and regression evaluation. Exclude individual employee scoring, automatic approval of consequential outputs and externally hosted scoring in the initial scope. If automated judges are later considered, evaluate errors by language, task and document type, and inspect disparities for relevant affected groups where appropriate. Research identifies position, verbosity and self-enhancement bias in LLM judges. It supplies a reason to test for these effects and provides no Phoenix-specific error estimate. [S07]

Use a human-labelled set, record disagreements, require human sign-off on release decisions, and test keyboard and screen-reader access for reviewers. Accessibility, consistency across affected groups, and rubric validity are unknown. Provide accessible review artifacts if interface access is inadequate. A synthetic set provides limited evidence about real users and may omit uncommon failure modes.

## 9. Technology radar placement

**Platforms and infrastructure → Assess (medium confidence).** Public capability evidence supports further investigation. Material feasibility and assurance evidence is missing, and there is no confirmed product blocker for the scoped synthetic scenario. The proposed platform sponsor should assign Platform, Security/Privacy and Data/AI owners to agree workload, boundaries, mandatory controls and exit rules.

**Assess → Trial:** Approve a named operator, synthetic data and fixed scope. Verify package provenance and security status, approved ingress, identity and egress boundaries, a finite retention configuration and a workable evaluator plan. Require baseline, metrics, stop conditions, and rollback ownership. **Trial → Adopt:** Require representative operational evidence, demonstrated mandatory controls and accepted economics. **Hold:** Apply if a critical blocker, mandatory prohibition or unacceptable risk is confirmed. No score overrides a hard stop.

**Proposed next review:** 2027-01-15 or earlier on receipt of the control and workload evidence, a material release/advisory, or a change to data, provider or use-case scope.

## Evidence and scope limitations

Public desk research only. Technical documentation establishes documented functionality within the limits of each source. No deployment, measurement, accessibility test, adversarial test, customer interview, contract review or independent product benchmark was completed.

## Source register

All sources accessed 2026-12-05. Grades follow the assessment brief. Independence refers to the source’s relationship to Phoenix.

| ID | Source and version/date | Grade and independence | Claims supported and limits |
|---|---|---|---|
| S01 | Arize AI and contributors, [Phoenix source repository and README](https://github.com/arize-ai/phoenix), rolling | G3, project | Identity, features, deployment, packages and integrations. Rolling descriptions require version confirmation. |
| S02 | Arize AI, [Phoenix releases](https://github.com/arize-ai/phoenix/releases), v22.0.0 and v22.0.1, 2026-11-20/21 | G1, project primary release record | Version, dates, migration notice and fix. Release history gives no reliability or support guarantee. |
| S03 | Arize AI, [Elastic License 2.0 at the assessed tag](https://github.com/Arize-ai/phoenix/blob/arize-phoenix-v22.0.1/LICENSE), v22.0.1 | G1, project primary license | Server license grant and restrictions. Component terms and specific operating models need review. |
| S04 | Arize AI, [Self-hosting](https://arize.com/docs/phoenix/self-hosting), rolling | G3, vendor | Deployment, documented fee model and configuration areas. No independent operational evidence. |
| S05 | Arize AI, [Configuration overview](https://arize.com/docs/phoenix/self-hosting/configuration), rolling | G3, vendor | Database, client endpoints, retention, metrics, telemetry, optional endpoints and integrations. Confirm exact version and defaults. |
| S06 | OpenTelemetry project, [OTLP specification](https://opentelemetry.io/docs/specs/otlp/), v1.12.0 as accessed | G1, independent protocol record | Trace transport specification. No Phoenix compatibility or loss guarantee for the proposed stack. |
| S07 | Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), v4, 2023-12-24 | G2, independent empirical research | Judge bias and limitations in studied tasks. No inference of Phoenix-specific performance. |
| S08 | European Union, [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), original act, 2016 | G1, independent primary law | Relevant questions under Arts. 5, 6, 28, 32, 35 and Chapter V. Applicability depends on actual processing. |
| S09 | European Union, [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), original act, 2024 | G1, independent primary law | Intended-purpose and classification context. No applicability or timing determination for this scenario. |
| S10 | Arize AI, [Self-hosting architecture](https://arize.com/docs/phoenix/self-hosting/architecture), rolling | G3, vendor | Storage, scaling and tenancy guidance. No local load or isolation evidence. |
