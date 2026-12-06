# CustomGPT.ai assessment

## Executive Summary

**Assess**, medium confidence.
Assess in D07. Trial requires evidence of source accuracy and controlled content lifecycle.

Assessment AS-AI-046-20261206-D2 · 2026-12-06 · Managed agent workspace, plan unverified Service build unverified · Provider-hosted web service · Processing and retention locations unverified

Managed CustomGPT.ai for source-linked answers over fictional support documentation.

## 1. General information

Scope covers a restricted agent with a small synthetic document set and separate manual escalation [AI-046-S01, AI-046-S02].

Evidence: AI-046-S01, AI-046-S02

## 2. Business value and objectives

Compare retrieval and validation time against keyword search. Include outdated and conflicting policies to test evidence selection.

## 3. Features and capabilities

Load versioned synthetic documents and verify citations manually against the passage and its effective date [AI-046-S01, AI-046-S02].

Evidence: AI-046-S01, AI-046-S02

## 4. SWOT analysis

Source links could shorten review. Stale indexing and irrelevant citations can produce convincing but unsupported answers.

## 5. Technology maturity and roadmap

Pin the reference corpus, test date and selected citation configuration.

## 6. Production readiness and scalability

Measure update lag after replacing one policy, answer latency and unsupported statements across question variants.

## 7. Security and data privacy

Use synthetic sources only and restrict access. Confirm the customer-facing citations would reveal only approved titles and URLs.

## 8. Bias, fairness and ethics

Check language variants and ambiguous queries. Expect clear uncertainty and route reviewers to the manual support channel.

## 9. Technology radar placement

Assess in D07. Trial requires evidence of source accuracy and controlled content lifecycle.

## Trial conditions

- Approve a versioned fictional corpus, reference passages, keyword comparator and escalation criteria.
- Set targets for claim support, suitable abstention and update delay. Retest after replacing and removing a source.
- Verify the private workspace and approved source visibility. Stop if a restricted fixture is disclosed.
- Rebuild the reference search from independently held source files and verify that discarded sources no longer influence answers.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Scope is a versioned fictional support corpus. Exclude client documents, live support records and private URLs. Citation display does not establish claim support. Removing a source in the interface does not verify its removal from retrieval or storage. Citation accuracy, appropriate abstention, source visibility and deletion propagation remain unverified.

## Source register

- **AI-046-S01** CustomGPT.ai, [Manage AI agent data](https://docs.customgpt.ai/docs/manage-ai-agent-data); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The provider documents ingesting and managing website and file sources. Limitations: Indexing latency, deletion propagation and answer quality remain unknown.
- **AI-046-S02** CustomGPT.ai, [Change how citations are displayed](https://docs.customgpt.ai/docs/how-to-change-the-response-source-1); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The product documents inline and end-of-response citation formats. Limitations: Citation presence does not establish that the referenced passage supports the answer.
