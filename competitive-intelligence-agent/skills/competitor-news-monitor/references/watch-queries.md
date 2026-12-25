# Watch queries

Per player, check these in order. Replace `{c}` with the player name, `{d}` with its domain,
`{since}` with the window start date (YYYY-MM-DD).

## Primary pages

- `{d}` newsroom, press, blog, "what's new" or release notes
- `{d}` pricing page (save the date read)
- `{d}` trust, security or data-residency page
- Regional sites: `{d}/uk`, `{d}/en-gb`, `{d}/au`, `{d}/en-au`, `.co.uk`, `.com.au`, `.co.nz` variants
- App-store and partner marketplace listings (accounting, productivity, CRM)

## Searches

```
"{c}" (launches OR announces OR introduces) after:{since}
"{c}" (acquires OR acquisition OR "agreed to buy") after:{since}
"{c}" (partnership OR integrates OR integration) after:{since}
"{c}" (pricing OR "price increase" OR plan) after:{since}
"{c}" ("data centre" OR "data center" OR residency OR hosting) (UK OR Australia OR "New Zealand")
"{c}" ("client portal" OR "document request" OR "e-signature") after:{since}
"{c}" [PRODUCT]
site:{d} [PRODUCT]
```

## Regional trade press filters

- US: site:cpapracticeadvisor.com OR site:accountingtoday.com OR site:lawnext.com
- UKI: site:accountingweb.co.uk OR site:legalfutures.co.uk OR site:legaltechnology.com OR site:internationalaccountingbulletin.com
- ANZ: site:accountantsdaily.com.au OR site:lawyersweekly.com.au OR site:itbrief.com.au OR site:cfotech.com.au OR site:itnews.com.au

## Google News RSS (for scheduled runs)

```
https://news.google.com/rss/search?q=%22{c}%22&hl=en-US&gl=US&ceid=US:en
https://news.google.com/rss/search?q=%22{c}%22&hl=en-GB&gl=GB&ceid=GB:en
https://news.google.com/rss/search?q=%22{c}%22&hl=en-AU&gl=AU&ceid=AU:en
```
