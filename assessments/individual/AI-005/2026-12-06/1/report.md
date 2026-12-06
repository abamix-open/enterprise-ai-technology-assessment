# Perplexity Comet assessment

## Executive Summary

**Assess**, medium confidence.
Assess only read-only review of public pages in an isolated profile. No sign-ins or external actions. Verify the actual data boundary before Trial.

Assessment AS-AI-005-20261206-D3 · 2026-12-06 · Comet Assistant in an isolated browser profile Client and assistant build unverified · Desktop browser with provider processing · Processing and retention locations unverified

Comet for supervised, read-only research over a fixed set of public documentation in a disposable browser profile.

## 1. General information

Scope covers supervised reading and synthesis from public documents. Connected apps, sign-ins and transactions are outside scope [AI-005-S01].

Evidence: AI-005-S01

## 2. Business value and objectives

Compare tasks with manual browsing, using the same query, approved sources and factual answer rubric.

## 3. Features and capabilities

Observe what content the assistant uses, which URLs it cites and whether it stops when interrupted [AI-005-S01]. Perplexity documents tab summarization and describes that current-tab and relevant history data may be transmitted to its service. [AI-005-S03]

Evidence: AI-005-S01, AI-005-S03

## 4. SWOT analysis

Integrated synthesis can shorten orientation. Incorrect citations or unintended context can increase review and governance effort.

## 5. Technology maturity and roadmap

Record browser version and assistant mode. Recheck permissions after upgrades.

## 6. Production readiness and scalability

Check statement-to-source support and completion time, including a task with intentionally insufficient information.

## 7. Security and data privacy

Use a clean profile without cookies from existing accounts, connections or imported data. Verify privacy settings and inspect test behavior [AI-005-S02].

Evidence: AI-005-S02

## 8. Bias, fairness and ethics

Check whether conflicting public sources are represented accurately. Treat summaries as research drafts requiring human verification.

## 9. Technology radar placement

Assess only read-only review of public pages in an isolated profile. No sign-ins or external actions. Verify the actual data boundary before Trial.

## Trial conditions

- Approve public source sets and answer rubrics. Disable connected accounts and define manual browsing as the comparator.
- Set citation and completion thresholds. Include conflicting and incomplete documentation.
- Verify read-only scope and stop behavior using the disposable profile. Stop on unapproved data or activity.
- Save a portable source and claim log. Remove the test profile and confirm the same tasks remain possible in the current browser.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Use public test pages only. Exclude credentials, private tabs, connected accounts and all write actions. Verify effective data scope, citations and access controls before Trial.

## Source register

- **AI-005-S01** Perplexity, [Comet Assistant puts you in control](https://www.perplexity.ai/en-GB/hub/blog/comet-assistant-puts-you-in-control); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider describes assistant activity indicators, stop controls and per-task browsing permission. Limitations: These descriptions do not establish control coverage or reliability for the intended build.
- **AI-005-S02** Perplexity, [Perplexity Privacy Notice](https://www.perplexity.ai/en-GB/hub/legal/privacy-notice); Public documentation, revision unpinned; accessed 2026-12-06. G1, Provider. The vendor describes browser privacy preferences and user choices. Limitations: Tenant controls and assistant processing of selected context need separate verification.
- **AI-005-S03** Perplexity, [Introducing Privacy Snapshot](https://www.perplexity.ai/en-GB/hub/blog/introducing-privacy-snapshot); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Perplexity documents tab summarization and describes that current-tab and relevant history data may be transmitted to its service. Limitations: The description is provider evidence. Actual egress, access restrictions, permission enforcement and retention are unverified.
