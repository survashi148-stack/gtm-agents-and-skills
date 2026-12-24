# Source catalog and query templates

## RSS patterns (no API key needed)

- Google News search: `https://news.google.com/rss/search?q={query}&hl={lang}-{CC}&gl={CC}&ceid={CC}:{lang}`
  - US: `hl=en-US&gl=US&ceid=US:en` - UK: `hl=en-GB&gl=GB&ceid=GB:en` - Ireland: `hl=en-IE&gl=IE&ceid=IE:en`
  - Australia: `hl=en-AU&gl=AU&ceid=AU:en` - New Zealand: `hl=en-NZ&gl=NZ&ceid=NZ:en`
- Reddit subreddit search: `https://www.reddit.com/r/{subreddit}/search.rss?q={query}&restrict_sr=1&sort=new&t=year`
- Reddit subreddit new posts: `https://www.reddit.com/r/{subreddit}/new/.rss`
- Many regulators, parliaments and law firms publish RSS; list the exact feed URLs in the region profile.

## Query templates

- Regulation: `"{law}" commencement`, `"{law}" guidance {year}`, `{regulator} consultation {topic}`, `{regulator} enforcement {vertical}`
- Market: `{category} market size {region}`, `{category} adoption survey {vertical} {year}`
- Competitor: `"{competitor}" launches`, `"{competitor}" acquisition`, `"{competitor}" pricing`, `"{competitor}" {region} data centre`
- Vertical demand: `{vertical} {region} cyber attack`, `{vertical} {region} consolidation private equity`, `{vertical} {region} technology survey`
- Voice of market: `{vertical pain} site:reddit.com`, `"{competitor}" alternative`, `"{competitor}" vs`
- Subject: `"{subject}" news`, `"{subject}" {region}`, `"{subject}" vulnerability`

## Trigger words that often mark a buying signal

mandate, deadline, commencement, comes into force, consultation, fine, penalty, breach,
ransomware, audit, due diligence, consolidation, acquired, private equity, migration,
end of life, price increase, data residency, sovereignty, client portal, e-signature.
