# DeepL API assessment

## Executive Summary

**Assess**, medium confidence.
Assess, medium confidence for further investigation. Confirm entitlement and controls, freeze a rights-cleared synthetic sample, and agree the quality and cost thresholds before Trial. Review on contractual detail, paired evidence or material API changes.

Assessment AS-AI-033-20261206-D1 · 2026-12-06 · Growth candidate Text API v2 · Hosted text translation API · Processing region unverified for the selected plan

The assessed subject is text translation through API v2, separate from the web and desktop translator. Growth is a candidate plan, with tenant price, quota and region unverified. [AI-033-S01, AI-033-S02]

## 1. General information

The assessed subject is text translation through API v2, separate from the web and desktop translator. Growth is a candidate plan, with tenant price, quota and region unverified. [AI-033-S01, AI-033-S02]

Evidence: AI-033-S01, AI-033-S02

## 2. Business value and objectives

Compare professional human translation of the same German support articles against machine translation followed by human editing. Publication owner sets critical-error tolerance. Measure reviewer minutes per accepted 1,000 source words and terminology adherence. Translation leads, product owners, IT, Operations, Privacy, procurement and readers are affected. Speed versus accuracy is owned by Content Operations.

## 3. Features and capabilities

API documentation lists glossary, context and tag handling options. Confirm supported combinations in the chosen language pair and entitlement. Test preservation of placeholders, markup and glossary terms. [AI-033-S01]

Evidence: AI-033-S01

## 4. SWOT analysis

Strength: documented API and terminology control. Weakness: operational dependence on a hosted service. Opportunity: reduce repetitive editing effort. Threat: a fluent translation can change safety-critical instructions or strip placeholders. These are scoped judgments. [AI-033-S01, AI-033-S02]

Evidence: AI-033-S01, AI-033-S02

## 5. Technology maturity and roadmap

Maturity is U for the proposed workflow. The endpoint and plans are documented, but plan-specific support, upgrade notifications and operational continuity are unconfirmed. Verify availability and contract before relying on them. [AI-033-S01, AI-033-S02]

Evidence: AI-033-S01, AI-033-S02

## 6. Production readiness and scalability

Plan a paired held-out test covering consistency, retries, placeholder round-trip, quota exhaustion and manual fallback. Meter billed characters and review time, and examine usage and the agreed contract rather than assuming an old API Pro rate. No performance or cost was measured. [AI-033-S01, AI-033-S02]

Evidence: AI-033-S01, AI-033-S02

## 7. Security and data privacy

Source text and optional context enter a hosted processing boundary. Verify actual regions, retention for the selected features, credentials, subprocessors, contractual terms and deletion. Establish content rights and lawful basis where necessary. Provider statements do not prove this tenant's controls. [AI-033-S02, AI-033-S03]

Evidence: AI-033-S02, AI-033-S03

## 8. Bias, fairness and ethics

Exclude regulated and safety-critical publication from the initial test. Have qualified reviewers adjudicate omissions, inclusive wording and terminology across document types. Test accessible output and guard against release without review.

## 9. Technology radar placement

Assess, medium confidence for further investigation. Confirm entitlement and controls, freeze a rights-cleared synthetic sample, and agree the quality and cost thresholds before Trial. Review on contractual detail, paired evidence or material API changes.

## Limitations

- Desk assessment based on provider documentation. No installation, tenant, output quality, operating performance or effective controls were tested.

## Source register

- **AI-033-S01** DeepL, [Translate Text API](https://developers.deepl.com/api-reference/translate/request-translation); Not recorded; accessed 2026-12-06. G3, Provider. Authenticates API requests and documents target language, context, glossary and tag options. Limitations: Documentary evidence only. No account or environment verification.
- **AI-033-S02** DeepL, [DeepL API plans](https://support.deepl.com/hc/en-us/articles/360021200939-DeepL-API-plans); Not recorded; accessed 2026-12-06. G3, Provider. Documents Developer, Growth and Enterprise offers; legacy API Pro and Free are no longer sold. Limitations: Documentary evidence only. No account or environment verification.
- **AI-033-S03** DeepL, [Security and data residency whitepaper](https://support.deepl.com/hc/en-us/article_attachments/27532887446428); Not recorded; accessed 2026-12-06. G3, Provider. Provider description of processing and residency options, subject to entitlement and terms. Limitations: Documentary evidence only. No account or environment verification.
