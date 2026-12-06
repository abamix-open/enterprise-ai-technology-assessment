# IBM watsonx.ai assessment

## Executive Summary

**Assess**, medium confidence.
Assess in D01. Trial depends on quality, reproducibility and verified runtime controls.

Assessment AS-AI-016-20261206-D3 · 2026-12-06 · Prompt Lab and Runtime, entitlement unverified Model and build unverified · IBM Cloud project and Runtime instance · Operating and processing regions unverified

Managed IBM watsonx.ai Prompt Lab and Runtime for classifying fictional document excerpts against a fixed rubric.

## 1. General information

Scope covers Prompt Lab and associated managed Runtime [AI-016-S01].

Evidence: AI-016-S01

## 2. Business value and objectives

Compare a controlled classification prompt with a simple reference workflow on the same fictional documents and frozen expected labels.

## 3. Features and capabilities

Record model selection, prompt and parameters for two repeated runs. Check which experiment details can be retained outside the service [AI-016-S01]. IBM documents saving prompt settings and variables as a standard notebook. Verify whether the selected setup can be reproduced independently [AI-016-S02].

Evidence: AI-016-S01, AI-016-S02

## 4. SWOT analysis

Shared projects may simplify collaboration. Availability changes and provider-specific prompt assets can complicate replay.

## 5. Technology maturity and roadmap

Confirm selected model version, target region and service entitlement. Keep a versioned test fixture.

## 6. Production readiness and scalability

Measure accuracy, elapsed time and reproduction effort. Check behavior when a model option is unavailable.

## 7. Security and data privacy

Verify role boundaries and applicable terms and processing locations for the chosen runtime. Use no client data.

## 8. Bias, fairness and ethics

Report errors by document style and ambiguous labels. Retain the review rationale and never use these classifications to make decisions about people.

## 9. Technology radar placement

Assess in D01. Trial depends on quality, reproducibility and verified runtime controls.

## Trial conditions

- Approve fictional documents, expected labels and a reference classification workflow.
- Set accuracy and repeatability thresholds. Retain the exact prompt, parameters, model ID and output records.
- Verify tenant roles, processing location and retention. Stop on unintended sharing or disclosure.
- Rebuild the experiment record from exported or independently recorded settings and rerun the reference workflow.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Classify fictional document excerpts. The notebook asset supports a documented representation of prompt settings. Actual runtime, regional availability, role enforcement and portability remain unverified. Separate from any governance product assessment.

## Source register

- **AI-016-S01** IBM, [IBM watsonx.ai Prompt Lab](https://www.ibm.com/docs/en/watsonx/saas?topic=prompts-prompt-lab); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. IBM documents prompting hosted foundation models in a project with an associated Runtime instance and role requirements. Limitations: Available models, residency, costs and actual role enforcement are unverified.
- **AI-016-S02** IBM, [Saving prompts](https://www.ibm.com/docs/en/watsonx/saas?topic=lab-saving-prompts); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. IBM documents saving prompt settings in templates or a standard Python notebook. Limitations: This does not establish a portable runtime or tenant-specific region, roles and entitlement.
