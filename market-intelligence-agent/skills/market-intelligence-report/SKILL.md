---
name: market-intelligence-report
description: Produce a daily market alert or weekly market intelligence digest for a B2B SaaS product. Use when asked to scan the market, track competitors, regulation or customer voice, or write a market intelligence report.
---

# Market intelligence report

Produce a scored, tagged, action-led market intelligence report for [PRODUCT].

## Before you start

Read these files from the repository's `agent/` folder:

- `company-context-template.md`: product, regions, segments and rules
- `source-tiers-template.md`: which sources to read, and how often
- `scoring-model.md`: how to score and rank each signal
- `workflow-tags.md`: theme and workflow tags, and the topic mix
- `report-structure.md`: the sections of each report

## Choose the report

- **Daily alert:** last 2 days, Tier 1 sources, only items that change a deal, campaign or battlecard this week. Follow `agent/prompts/daily-alert.md`.
- **Weekly digest:** last 7 days, Tier 1 and Tier 2 sources, plus the 90-day calendar. Follow `agent/prompts/weekly-digest.md`.

## Rules

- Every item has a named, dated source. Mark anything unconfirmed `[TO VERIFY]`.
- Every item has a "so what", an owner team and a timing.
- Keep security and regulation to at most 30% of the report.
- Never include internal or confidential company data in a report that leaves the company.
