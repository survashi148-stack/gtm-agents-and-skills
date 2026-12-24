---
name: regulatory-radar
description: Builds a dated register of the laws, rules, standards and government programmes that change demand in a market - what is in force, what commences soon, what is proposed - and explains which business problem each one creates. Use for compliance-driven GTM, regulatory scans, "what regulation affects X in region Y", or when a market report needs a compliance landscape section.
---

# Regulatory radar

## What to capture for each item

| Field | Notes |
|---|---|
| Instrument | Official name, and the short name buyers use |
| Jurisdiction and regulator | Who enforces it |
| Status | `in force` / `commencing <date>` / `passed, awaiting rules` / `bill` / `consultation` / `proposed` |
| Key dates | Royal Assent or signature, each commencement stage, consultation close |
| Who is in scope | Sectors, size thresholds, turnover thresholds |
| Obligations | Only those that touch the subject's use case (records, sharing, retention, breach reporting, supplier duties, identity checks, signatures) |
| Penalties | Maximum fines or sanctions, if stated |
| Demand implication | The business problem it creates, written as a hypothesis |
| Sources | A primary source plus one expert explainer |

## Method

1. Start from the regulations in the region block, then search for new ones with the query templates in `source-sweep`.
2. Always confirm the current status on a primary source (legislation register, regulator, parliament tracker). Commentary goes out of date fast.
3. Look for **flow-down duties**: rules that bind regulated firms and so reach their suppliers (outsourcing, material service provider, supply-chain security clauses). These often create demand among firms that are not regulated themselves.
4. Look for **cadence changes**: rules that turn an annual task into a quarterly or continuous one (digital tax, continuous due diligence). Cadence changes multiply transactions and are strong demand signals.
5. Rank items by `timing x scope x relevance to the subject`, and note which are safe to use in messaging today (in force) and which are not yet (proposed).

## Output

A register table sorted by next key date, then a short paragraph per top-5 item: what it
is, when it bites, who it affects, and the problem it creates. Close with
"What to watch next quarter".

Never give legal advice. Say "this is a research summary, not legal advice" once.
