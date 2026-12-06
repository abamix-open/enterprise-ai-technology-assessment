# plugnpl.ai assessment

## Executive Summary

**Assess**, medium confidence.
Assess the documented current read-only assistant design for fictional policy documents. Exclude roadmap features, connectors with write access and real deployment.

Assessment AS-AI-023-20261206-D3 · 2026-12-06 · Current Supporthub read-only assistant design Edition, inference model and build unverified · Customer-tenant deployment design · Actual inference and processing locations unverified

plugnpl.ai in an isolated Azure evaluation environment for read-only answers over a synthetic policy collection.

## 1. General information

Scope covers an isolated tenant project and read-only synthetic document retrieval. Agents that act on other systems are outside scope [AI-023-S01, AI-023-S02].

Evidence: AI-023-S01, AI-023-S02

## 2. Business value and objectives

Compare the same fictional policy questions against a minimal managed retrieval workflow with identical source documents.

## 3. Features and capabilities

Record infrastructure inventory, chosen model, permissions and document update behavior [AI-023-S01]. The provider identifies the tenant deployment model and distinguishes the customer, deployer, Azure and model provider roles. [AI-023-S03]

Evidence: AI-023-S01, AI-023-S03

## 4. SWOT analysis

Tenant deployment may improve visibility. Additional services and model configuration add operating responsibilities.

## 5. Technology maturity and roadmap

Verify deployment entitlement, maintainership and supported upgrade and removal procedures.

## 6. Production readiness and scalability

Measure deployment effort, correctness, response latency and ability to restore before expanding scope.

## 7. Security and data privacy

Verify actual endpoint and data paths as well as workload roles and retention. Use no client data or production credentials.

## 8. Bias, fairness and ethics

Check source attribution and handling of ambiguous policies. Retain human review for business decisions.

## 9. Technology radar placement

Assess the documented current read-only assistant design for fictional policy documents. Exclude roadmap features, connectors with write access and real deployment.

## Trial conditions

- Approve synthetic policies, isolated Azure scope and a minimal reference workflow.
- Set thresholds for source support, latency, operating effort and document update propagation.
- Verify role separation, deployed resources, data paths and region. Stop on unapproved service calls or changes.
- Export configuration and approved evidence. Remove the test deployment and rerun the comparison from independent fixtures.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Desk assessment limited to fictional policy documents and the documented current assistant design. Exclude roadmap features, external writers, production connectors and any deployment. Publisher descriptions do not establish tenant isolation or actual model data flow.

## Source register

- **AI-023-S01** plugnpl.ai, [plugnpl.ai platform](https://www.plugnpl.ai/en/platform); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The vendor describes tenant-hosted deployment, multiple models and enterprise integrations. Limitations: The advertised boundary does not independently verify each inference path or tenant configuration.
- **AI-023-S02** just experts GmbH, [Microsoft Marketplace listing](https://marketplace.microsoft.com/en-us/product/justexperts.plugnpl_ai_01); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The publisher describes Azure-hosted Supporthub and retrieval and access features. Limitations: Marketplace listing contains publisher claims. Confirm availability, support and terms for the selected offer.
- **AI-023-S03** just experts GmbH, [plugnpl.ai security architecture](https://www.plugnpl.ai/en/security); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The provider identifies the tenant deployment model and distinguishes the customer, deployer, Azure and model provider roles. Limitations: Publisher documentation describes the design. It does not verify installed isolation, real model traffic, terms or roadmap delivery.
