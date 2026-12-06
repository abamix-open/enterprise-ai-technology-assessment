# Process.Science assessment

## Executive Summary

**Assess**, medium confidence.
Assess the documented Process.Science Power BI visual and event-log inputs. Confirm role isolation, output counts, refresh and egress before Trial.

Assessment AS-AI-022-20261206-D3 · 2026-12-06 · ps4pbi Power BI integration Visual and environment versions unverified · Power BI visual and synthetic event log · Model hosting and visual data egress unverified

Process mining in Power BI for synthetic invoice approval event logs.

## 1. General information

Scope is limited to the Power BI integration [AI-022-S01].

Evidence: AI-022-S01

## 2. Business value and objectives

Compare the custom visual against a native Power BI report using the same synthetic variant counts and cycle-time calculations.

## 3. Features and capabilities

Model case ID, activity and timestamp. Use held-out traces for variant and duration checks [AI-022-S01, AI-022-S02]. Microsoft corroborates event-log input conventions for its native process-mining capability. [AI-022-S03]

Evidence: AI-022-S01, AI-022-S02, AI-022-S03

## 4. SWOT analysis

Existing BI models can simplify access. Missing or misordered events can produce misleading process maps.

## 5. Technology maturity and roadmap

Verify intended Power BI mode, visual version and licensing with the vendor.

## 6. Production readiness and scalability

Measure refresh and interaction time on representative volumes. Test ambiguous timestamps and missing events.

## 7. Security and data privacy

Test two scoped roles and inspect visual data flows before introducing real event data [AI-022-S01].

Evidence: AI-022-S01

## 8. Bias, fairness and ethics

Use aggregate process indicators. Missing events and different teams' workload mixes can distort comparisons.

## 9. Technology radar placement

Assess the documented Process.Science Power BI visual and event-log inputs. Confirm role isolation, output counts, refresh and egress before Trial.

## Trial conditions

- Approve a synthetic log with known variants, missing events and role partitions.
- Agree error and refresh tolerances. Compare counts and durations with reference SQL and the native report.
- Verify role isolation and visual data egress in the intended Power BI environment.
- Remove the visual and confirm that the original model and native reference report still work.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Use only synthetic invoice events. Verify mapping, compatibility, egress and actual row-level security. Provider describes the visual and the native documentation supports only the reference comparator.

## Source register

- **AI-022-S01** Process.Science, [Power BI integration](https://www.process-science.com/products/power-bi-integration); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider documents a custom Power BI visual and event logs with case ID, activity and timestamp. Limitations: Compatibility and row-level security claims need verification in the intended environment.
- **AI-022-S02** Process.Science, [Process mining tool](https://www.process-science.com/knowledge-insights/process-mining-tool); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider describes process maps and variant-analysis capabilities. Limitations: The described features do not establish completeness on imperfect event logs.
- **AI-022-S03** Microsoft, [Data requirements for the native comparison](https://learn.microsoft.com/en-nz/power-automate/process-mining-processes-and-data); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. Microsoft corroborates event-log input conventions for its native process-mining capability. Limitations: This source supports comparator design and does not establish third-party visual row-level security or fidelity.
