# Chatbase assessment

## Executive Summary

**Assess**, medium confidence.
Assess a fictional helpdesk queue with one approved human handoff route. Verify escalation, fallback and transcript visibility before Trial.

Assessment AS-AI-039-20261206-D3 · 2026-12-06 · Hosted Helpdesk with one handoff route to confirm Service build, plan and connection unverified · Provider-hosted test agent and authorized test queue · Processing and retention locations unverified

Managed Chatbase Helpdesk for a fictional support queue and authorized handoff to a human tester.

## 1. General information

Scope covers one isolated support workspace. Product actions and real customer channels are excluded [AI-039-S01, AI-039-S02].

Evidence: AI-039-S01, AI-039-S02

## 2. Business value and objectives

Compare a controlled FAQ set against manual support, including cases with no answer and cases that require escalation.

## 3. Features and capabilities

Review scripted handoffs for correct queue, useful context and visible status [AI-039-S01]. The provider distinguishes ticket escalation, Zendesk Messaging and live chat via Sunshine. [AI-039-S03]

Evidence: AI-039-S01, AI-039-S03

## 4. SWOT analysis

Combined support and escalation can reduce repeated questions. Wrong answers or dropped handoffs can shift effort to staff.

## 5. Technology maturity and roadmap

Record plan, workspace controls and configured workflow when a test is authorized.

## 6. Production readiness and scalability

Exercise after-hours and unavailable-agent behavior. Measure incorrect answers, lost context and duplicate handoffs.

## 7. Security and data privacy

Use fictional issues with no real identifiers. Verify workspace access and retention before considering any ticket integration [AI-039-S02].

Evidence: AI-039-S02

## 8. Bias, fairness and ethics

Check equivalent treatment across paraphrases and language variants. Require reviewers to verify promised actions and escalation decisions.

## 9. Technology radar placement

Assess a fictional helpdesk queue with one approved human handoff route. Verify escalation, fallback and transcript visibility before Trial.

## Trial conditions

- Approve a fictional catalogue, support policy and expected escalation outcomes with a manual comparator.
- Set thresholds for supported answers and complete handoff. Test repeated requests and unavailable operators.
- Verify workspace access, data removal and an isolated queue. Stop on unintended sharing or a real outbound action.
- Disable the test workflow, recover allowed fixture transcripts and demonstrate that manual service remains usable.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Use fictional dialogue in an isolated test environment. Confirm queue fallback, minimum transcript transfer, role boundaries and entitlement. Exclude real customer tickets and production permissions.

## Source register

- **AI-039-S01** Chatbase, [Chatbase Helpdesk](https://www.chatbase.com/features/helpdesk); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider describes tickets and live human handoff with conversation context. Limitations: Actual queue routing, context fidelity and entitlement need controlled verification.
- **AI-039-S02** Chatbase, [Chatbase Security](https://www.chatbase.com/security); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Chatbase describes private agent visibility and publishes its security and data handling statements. Limitations: Provider statements require contract and configuration review for a selected plan.
- **AI-039-S03** Chatbase, [Chatbase integration guide for Zendesk](https://www.chatbase.co/blog/ai-agents-zendesk-integration); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The provider distinguishes ticket escalation, Zendesk Messaging and live chat via Sunshine. Limitations: Actual entitlement, queue fallback and transcript disclosure remain untested.
