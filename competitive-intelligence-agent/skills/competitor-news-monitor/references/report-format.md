# Report format: weekly digest and monthly round-up

The structure every competitive report follows, built from CI practice (Product Marketing
Alliance newsletter template, Klue intel-digest guidance, Crayon State of CI, Contify report
guide, Competitive Intelligence Alliance leadership briefing, the Key Intelligence Topics
framework). Sample issue: `samples/weekly-digest-sample.md` (fictional). Full run prompts:
`agent/prompts/weekly-digest.md`, `agent/prompts/monthly-roundup.md`. Sources:
`context/sources.md` and `context/source-registry-template.csv`.

## Principles

1. **Conclusion first.** Each item's headline is the finding, not the topic (CI Alliance).
2. **Fact, impact, action.** Every move says what happened, why it matters to [PRODUCT] (a hypothesis with confidence) and what to do (Klue). A story without a "why" is cut.
3. **Two readers, two layers.** Leadership gets strategic moves, funding, leadership changes, threat levels and decisions; GTM teams get talk tracks, objections and battlecard changes (Klue, PMA).
4. **Every section ends in an action** with an owner role and a due date, or "No action this week". All actions also sit in one table near the top.
5. **3 to 10 stories a week.** Same send day every week. Leadership part readable in about 2 minutes.
6. **Trends, not just events.** Threat levels carry a trend against the last issue; the monthly shows themes and levels over time (PMA, KIT early-warning topics).
7. **Visuals that state the finding.** Chart titles carry the number. Email charts are HTML tables (no images, SVG or scripts); Doc charts are drawn from rows.
8. **Field input is welcome but separate.** A "Field notes (internal)" box is left empty for the owner to fill before forwarding; the agent never fills it (Crayon: field insight plus web intelligence).
9. **Every claim linked and dated**; vendor surveys reported as the vendor's claim; [TO VERIFY] for anything unconfirmed; draft claims (DC-n) go to claims review.

## Threat levels

| Level | Meaning |
|---|---|
| High | Attacking [PRODUCT] deals or claims now, or removing a [PRODUCT] differentiator in a core vertical or region |
| Elevated | Narrowing a differentiator or targeting [PRODUCT]'s buyers |
| Guarded | Relevant move with limited reach |
| Low | Quiet or off-target |

Trend: up, down or steady against the previous issue, with the reason. Impact per move: 1 (noise) to 5 (changes deals this quarter).

## Weekly digest

Header with key numbers, then:
1. Bottom line (up to 3: what changed, so what, suggested move)
2. Actions this week (table: action, owner, due)
3. For leadership: threat board; competitor-by-theme heatmap; what it means; funding and momentum (when Crunchbase or filings show news); customer voice (Capterra ratings); analyst view; by region with sources checked; decisions and asks
4. For GTM teams: sales talk tracks (buyer line, question, DC-n answer, landmine); battlecard change log; marketing, partners, product (parity watch); field notes (internal, empty)
5. Claims watch (pages naming [PRODUCT])
6. The moves (evidence table)
7. Early warning and next 90 days
8. Quiet, not checked, open questions
9. Sources

## Monthly round-up

1. Executive one-pager (bottom line, top 3 shifts, threat board month over month, decisions)
2. Actions for next month, with status of last month's
3. Themes and trend lines
4. Competitor scorecards
5. Funding and momentum (Crunchbase, filings)
6. Customer voice and public win-loss signals
7. Analyst and market view
8. By region
9. GTM plays and battlecard change log
10. Landscape changes (proposals)
11. Claims watch
12. Next month's watch list and open questions
13. Appendix: all moves, sources

## History

Append each issue's moves and threat levels to `runs/history/moves-log.csv` and
`runs/history/threat-levels.csv` so trends are computed, not remembered.
