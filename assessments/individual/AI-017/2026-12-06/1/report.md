# Kore.ai assessment

## Executive Summary

**Assess**, medium confidence.
Assess fictional voice routing and a human handoff through one supported Voice Gateway integration. Confirm edition and measure context and fallback before Trial.

Assessment AS-AI-017-20261206-D3 · 2026-12-06 · Voice Gateway and supported transfer integration, entitlement unverified Edition and build unverified · Hosted conversational support and isolated test queue · Processing and telephony regions unverified

Kore.ai conversational support assistant for fictional voice requests and human handoff in an isolated queue.

## 1. General information

Scope covers one supported voice channel with read-only FAQ and test queue escalation [AI-017-S01, AI-017-S02].

Evidence: AI-017-S01, AI-017-S02

## 2. Business value and objectives

Compare menu routing against the assistant on fixed intents, ambiguity and requests requiring a human.

## 3. Features and capabilities

Inspect destination, transcript context and customer-visible status at handoff [AI-017-S01]. Integration-partner documentation describes a setup using Kore.ai Voice Gateway and separate transfer and timeout settings. [AI-017-S03]

Evidence: AI-017-S01, AI-017-S03

## 4. SWOT analysis

Natural speech can simplify intake. Accent-related errors and integration gaps can affect completion.

## 5. Technology maturity and roadmap

Confirm current edition, transfer compatibility and supported language before testing.

## 6. Production readiness and scalability

Measure correct routes, transfer delay and missing context when a test operator is available or unavailable.

## 7. Security and data privacy

Use fictional records and a closed queue. Verify call and transcript sharing, recording controls and rights before real calls.

## 8. Bias, fairness and ethics

Check performance across speaking styles. Offer direct human access and verify that unsupported cases escalate.

## 9. Technology radar placement

Assess fictional voice routing and a human handoff through one supported Voice Gateway integration. Confirm edition and measure context and fallback before Trial.

## Trial conditions

- Approve a fictional intent set, disconnected test queue and explicit menu comparator.
- Set thresholds for intent accuracy, transfer delay and preservation of approved context.
- Verify role boundaries and test-only destinations. Stop on unintended call routing or recording.
- Export a bounded evidence record, disable the test integration and verify the manual routing fallback.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Use fictional voice requests and closed test queue. Keep real calls and records out. Verify receiving integration, fallback, context transfer, recording controls and rights before wider use.

## Source register

- **AI-017-S01** Kore.ai, [Kore.ai agent platform release notes](https://github.com/Koredotcom/docs-v2/blob/main/agent-platform/release-notes/recent-updates.mdx); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Kore.ai documents voice channel transfer and describes context transfer to supported receiving systems. Limitations: Release notes do not establish feature coverage for the chosen edition or integration.
- **AI-017-S02** Kore.ai, [Virtual Assistant Platform Architecture](https://catalogartifact.azureedge.net/publicartifacts/koredotai.xo_platform_public-e46cb44d-73bb-4030-8b55-c212e191b501/Artifacts/Documents/Kore.ai_Virtual_Assistant_Platform_Architecture.pdf#page=12); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The architecture guide describes conditional dialog handoff to a live agent. Limitations: Historical provider documentation. Confirm current product and integration boundaries.
- **AI-017-S03** Zoom, [Kore.ai Virtual Assistant connector](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0057638); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Integration-partner documentation describes a setup using Kore.ai Voice Gateway and separate transfer and timeout settings. Limitations: Applies to the documented Zoom integration. Tenancy, edition, effective controls and actual transfer results remain unverified.
