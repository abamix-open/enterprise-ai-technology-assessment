# Cohere Rerank 3.5 assessment

## Executive Summary

**Assess**, medium confidence.
Assess the documented rerank-v3.5 API for second-stage ranking of synthetic document collections. Current documentation lists the model. Measured relevance, availability in the chosen account, latency and fallback remain open before Trial.

Assessment AS-AI-064-20261206-D3 · 2026-12-06 · Hosted Rerank API v2 rerank-v3.5 · Provider-hosted second-stage reranking · Processing and retention locations unverified

Cohere API v2 documentation, no invocation

## 1. General information

Cohere released Rerank 3.5 on 2 December 2024. Scope is Cohere-hosted API v2, model identifier rerank-v3.5, for an assumed German internal knowledge-search workflow on 6 December 2026. Target tenancy, contract, processing regions and current account entitlement are unknown. [AI-064-S01, AI-064-S02]

Evidence: AI-064-S01, AI-064-S02

## 2. Business value and objectives

Compare baseline first-stage order against the same candidate set reranked. Proposed indicators are nDCG@10 by language and query type, p95 added latency in milliseconds, and charge per evaluated query. No uplift or price is claimed. Business/search owners want more relevant results; IT and AI engineering own integration and relevance labels; Operations and Procurement need latency, unit economics and fallback; Security and Privacy own the content boundary. Affected search users should adjudicate relevant results. The sponsor owns the relevance versus latency and disclosure trade-off.

## 3. Features and capabilities

API v2 documents a query, text candidates and results that identify candidate indices and relevance scores. It documents bearer authentication and truncation. Test a pinned client and input limits in the chosen account. Provider success claims do not establish local retrieval uplift. [AI-064-S01, AI-064-S02, AI-064-S03] Cohere currently lists rerank-v3.5 in the Rerank model catalogue and documents its text modality. [AI-064-S05]

Evidence: AI-064-S01, AI-064-S02, AI-064-S03, AI-064-S05

## 4. SWOT analysis

Strength: bounded integration over an existing candidate set. Weakness: runtime dependency and input limits. Opportunity: evaluate improved ordering without replacing first-stage search. Threat: service failure or truncated context degrades results. These are scenario judgments grounded in the documented interface. [AI-064-S02, AI-064-S03]

Evidence: AI-064-S02, AI-064-S03

## 5. Technology maturity and roadmap

Cohere lists the pinned model in its current catalogue. Verify account entitlement and applicable support before Trial [AI-064-S05].

Evidence: AI-064-S05

## 6. Production readiness and scalability

Readiness is U for the target tenant. Test bounded candidate lists, long-text behavior, timeout, instrumentation, p95 added latency, error budget, retry bounds and fallback to baseline order. Assess usage, integration, monitoring, contractual support and exit costs. No load or recovery test was run. [AI-064-S02, AI-064-S03]

Evidence: AI-064-S02, AI-064-S03

## 7. Security and data privacy

Queries and candidates cross the proposed hosted-service boundary. Vendor commitments vary with account and deployment. Verify region, retention, training use, subprocessors, access, encryption, key management and deletion against actual terms before any client data. Establish lawful basis where relevant and rights to process query and document content. No contractual or compliance assurance is inferred. [AI-064-S02, AI-064-S04]

Evidence: AI-064-S02, AI-064-S04

## 8. Bias, fairness and ethics

Use is internal retrieval support; exclude consequential person-ranking. Assess errors and relevance across German and other in-scope languages, jargon and ambiguous queries. Preserve baseline fallback and human adjudication. Actual disparity and accessibility effects are unverified.

## 9. Technology radar placement

Assess the documented rerank-v3.5 API for second-stage ranking of synthetic document collections. Current documentation lists the model. Measured relevance, availability in the chosen account, latency and fallback remain open before Trial.

## Trial conditions

- Freeze evaluation corpus, thresholds and approved test scope
- Verify pinned model access, relevance and latency
- Verify data flow and account terms
- Demonstrate baseline fallback and stop rules

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Use synthetic queries and documents only. Exclude person-ranking and client data. Account entitlement, controls, relevance and latency remain unverified.

## Source register

- **AI-064-S01** Cohere, [Announcing Rerank-v3.5](https://docs.cohere.com/changelog/rerank-v3.5); 2024-12-02; accessed 2026-12-06. G5, Provider. Release announcement and API changes Limitations: Vendor release artifact; performance descriptions are vendor claims.
- **AI-064-S02** Cohere, [Rerank API v2](https://docs.cohere.com/reference/rerank); Rolling documentation; accessed 2026-12-06. G3, Provider. Documented inputs, authentication, result order and truncation Limitations: Endpoint documentation covers multiple models.
- **AI-064-S03** Cohere, [Best practices for using Rerank](https://docs.cohere.com/docs/reranking-best-practices); Rolling documentation; accessed 2026-12-06. G3, Provider. Model-specific limits and score interpretation Limitations: No target latency, quality or tenant results.
- **AI-064-S04** Cohere, [Enterprise Data Commitments](https://cohere.com/enterprise-data-commitments?hsa_mt=b); Rolling vendor statement; accessed 2026-12-06. G3, Provider. Vendor describes account- and deployment-dependent commitments Limitations: No negotiated terms, tenant or model-specific confirmation.
- **AI-064-S05** Cohere, [Overview of Cohere models](https://docs.cohere.com/docs/models); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Cohere currently lists rerank-v3.5 in the Rerank model catalogue and documents its text modality. Limitations: Account entitlement, real tenant controls, support terms and measured quality are unverified.
