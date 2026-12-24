---
name: source-sweep
description: Sweeps the full source set for a market - news, RSS feeds, Reddit and practitioner forums, analyst and research firms, government and regulator publications, industry bodies, company newsrooms and review sites - and returns a deduplicated, dated lead list. Use at the start of any market scan, competitive watch or digest, or when asked to "pull everything on" a market or topic.
---

# Source sweep

Goal: a wide, deduplicated list of leads (title, source, date, URL, one-line why-it-matters)
that later steps verify and score. Breadth here, rigour later.

## Source tiers (search all tiers every run)

| Tier | Examples | Weight |
|---|---|---|
| T1 Primary | Regulators, legislation sites, parliament bill trackers, central banks, statistics offices, company investor relations and press releases | Highest |
| T2 Expert | Law-firm briefings, Big 4 and consultancy research, analyst firms (Gartner, IDC, Forrester, Everest, Verdantix), industry bodies | High |
| T3 Trade and news | Trade press for each vertical, national business press, tech press | Medium |
| T4 Community | Reddit, practitioner forums, LinkedIn posts, Hacker News, Stack Exchange, community Slack and Discord summaries made public | Signal, not proof |
| T5 Reviews and pricing | G2, Capterra, TrustRadius, Gartner Peer Insights, app marketplaces, vendor pricing pages | Competitive evidence |

See `references/source-catalog.md` for feed URL patterns (Google News RSS, Reddit RSS,
regulator RSS) and query templates.

## Method

1. Build queries from the profile: `{subject}`, each competitor, each vertical x region, each regulation named in the region block, and the trigger words in `references/source-catalog.md`.
2. Pull the RSS feeds listed in the profile first (fast, dated). Then run web searches for each query. Restrict to the last 12 months for `full` mode, the last 7 to 31 days for `digest` mode.
3. For Reddit and forums, search the subreddits and communities named in the region block. Record the thread title, community, date and the gist of the top replies. Never copy usernames or personal details.
4. Deduplicate by URL and by story (keep the primary source when several outlets cover one event).
5. Output a table: `id | tier | category | title | source | date | url | why it may matter`.

Categories: `regulation`, `government`, `analyst`, `market-news`, `competitor`, `vertical-demand`, `voice-of-market`, `pricing`, `subject-news`.

## Quality bar

- At least 3 T1 sources and 3 T4 sources per run, or say why not.
- Flag any lead older than 12 months as background, not news.
- If a site blocks access, note it and use another source for the same fact. Do not use caches or mirrors to get round a block.
