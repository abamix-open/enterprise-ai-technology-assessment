# Firecrawl assessment

## Executive Summary

**Assess**, medium confidence.
Assess the documented single-page Markdown interface on evaluator-owned public fixtures. Confirm fidelity, explicit failure behaviour and an approved collection boundary before Trial.

Assessment AS-AI-028-20261206-D3 · 2026-12-06 · Hosted single-page Scrape API v2 Service build and plan unverified · Provider-hosted document extraction · Processing and retention locations unverified

Managed Firecrawl single-page Markdown extraction on a small allowlist of public test pages controlled by the evaluator.

## 1. General information

Scope covers one request per allowed page and Markdown plus metadata [AI-028-S01].

Evidence: AI-028-S01

## 2. Business value and objectives

Compare a basic parser and Firecrawl on the same fixtures, including an ordinary page, a rendered page and a page with a table.

## 3. Features and capabilities

Compare extracted headings, links and cell values with a hand-checked reference [AI-028-S01]. The provider documents a single-page Markdown response with HTTP failure cases. [AI-028-S02]

Evidence: AI-028-S01, AI-028-S02

## 4. SWOT analysis

Hosted rendering may reduce parser upkeep. Content filtering can discard qualifications or change reading order.

## 5. Technology maturity and roadmap

Record interface version, parameters and selected plan. Measure time on the same fixture set.

## 6. Production readiness and scalability

Test explicit failure on unavailable content and attribute successful records to their correct URLs and timestamps.

## 7. Security and data privacy

Use only evaluator-owned public fixtures and document access authorization. Stop on any unapproved URL or data transfer.

## 8. Bias, fairness and ethics

Review missing footnotes, caveats and source attributions before extracted text feeds a downstream tool.

## 9. Technology radar placement

Assess the documented single-page Markdown interface on evaluator-owned public fixtures. Confirm fidelity, explicit failure behaviour and an approved collection boundary before Trial.

## Trial conditions

- Approve controlled public pages, allowlist and expected extracted content.
- Set thresholds for missed text, fidelity and latency. Compare outcomes with the baseline parser.
- Verify URL restrictions and processing terms. Keep credentials, restricted pages and confidential source material outside the test.
- Keep source fixtures and independently parse them again. Archive outputs with their source URLs and remove test data from the service.

## Limitations

- Desk assessment based on public documentation. The Assess rating supports further investigation. No controlled operating outcome was tested.
- Scope covers Markdown extraction from evaluator-owned public fixtures only. Exclude credentials, private targets, crawling, and browser actions. Fidelity, failure handling and processing terms remain to be verified.

## Source register

- **AI-028-S01** Firecrawl, [Firecrawl Scrape](https://www.firecrawl.dev/scrape); Public documentation, revision unpinned; accessed 2026-12-06. G5, Provider. The provider describes returning Markdown and metadata from rendered web pages. Limitations: The provider description does not establish exact preservation of text, links or table semantics.
- **AI-028-S02** Firecrawl, [Scrape API reference](https://docs.firecrawl.dev/api-reference/endpoint/scrape); Public documentation, revision unpinned; accessed 2026-12-06. G3, Provider. The provider documents a single-page Markdown response with HTTP failure cases. Limitations: No extraction fidelity, access terms or operating performance were tested.
