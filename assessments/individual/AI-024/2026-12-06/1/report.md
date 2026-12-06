# Predictwiser.Cloud assessment

## Executive Summary

**Assess**, medium confidence.
Assess the documented demand planning workflow for a synthetic weekly product portfolio. Verify cutoff controls, export and planner comparison before Trial.

Assessment AS-AI-024-20261206-D3 · 2026-12-06 · Weekly demand planning with planner review Model and build unverified · Provider-hosted forecasting workflow · Processing, storage and transfer locations unverified

Optiwiser demand forecasts for one synthetic product portfolio and a fixed weekly planning horizon.

## 1. General information

Scope covers read-only weekly forecasting on synthetic demand. Automated inventory orders and staffing decisions are excluded [AI-024-S01].

Evidence: AI-024-S01

## 2. Business value and objectives

Compare predictions against a seasonal naive baseline using rolling cutoffs, identical horizons and held-out actuals.

## 3. Features and capabilities

Measure errors by demand profile and distinguish forecasts from inventory recommendations. Check promotional inputs available at prediction time [AI-024-S01, AI-024-S02]. The externally hosted case record names Predictwiser.Cloud and describes an ERP data handoff and review of planning proposals. [AI-024-S03]

Evidence: AI-024-S01, AI-024-S02, AI-024-S03

## 4. SWOT analysis

External demand drivers may help on promotional weeks. Sparse or shifting demand can produce biased forecasts.

## 5. Technology maturity and roadmap

Confirm supported import, forecast horizon, entitlement and export before access is arranged.

## 6. Production readiness and scalability

Measure absolute error and signed bias by volume group. Include intermittent demand and a simulated promotion.

## 7. Security and data privacy

Keep business sales and supplier records outside scope. Verify access, processing location and correction of uploaded test data.

## 8. Bias, fairness and ethics

Report weak performance on low-volume products. Require human disposition of changes to demand plans.

## 9. Technology radar placement

Assess the documented demand planning workflow for a synthetic weekly product portfolio. Verify cutoff controls, export and planner comparison before Trial.

## Trial conditions

- Approve synthetic weekly series, rolling cutoff dates and seasonal naive reference formulas.
- Set thresholds for accuracy and bias by demand group. Exclude inputs unavailable at each cutoff.
- Verify data handling and roles with synthetic inputs. Keep production integrations and automatic procurement outside scope.
- Export forecasts with the cutoffs, horizons and product IDs and reproduce the backtest independently.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Desk assessment of workflow fit on a synthetic portfolio. No customer data, procurement decisions or production changes. The published case does not establish accuracy, cutoff-safe evaluation, exact import or export formats, entitlement or measured savings.

## Source register

- **AI-024-S01** Optiwiser, [Predictwiser.Cloud services](https://www.optiwiser.io/en/services); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider describes forecasting using historical sales and additional factors such as promotions and holidays. Limitations: Vendor material does not verify accuracy, implementation time or the intended input and export formats.
- **AI-024-S02** Optiwiser, [Optiwiser 2026 catering demonstration](https://www.optiwiser.io/en-news/optiwiser-at-gategroup-open-innovation-day-2026); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The vendor describes a sector demonstration linking forecasts to planning. Limitations: A reported demonstration does not establish performance on the proposed portfolio.
- **AI-024-S03** KLAV, [KLAV case record on Predictwiser.Cloud at Hammermühle](https://www.klav.de/wissensspeicher/wissensspeicher/anwendung-einer-ki-basierten-supply-chain-bei-der-hammermuehle-gmbh); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The externally hosted case record names Predictwiser.Cloud and describes an ERP data handoff and review of planning proposals. Limitations: The catalogue attributes the case to Optiwiser. It corroborates workflow provenance, not forecast accuracy, independent validation, export format or general performance.
