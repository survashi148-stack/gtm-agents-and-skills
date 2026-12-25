# Context repository (template)

The facts the agent works from. Fill these in for your own product before the first run.
Every file here ships with placeholders or fictional sample entries ("Lumen Files" and its
made-up rivals), so you can run the build script and see the shape of the output.

| File | What to put in it |
|---|---|
| `product/positioning.md` | Your product's public category, product areas, industries, integrations and dated launches |
| `taxonomy.md` | How players are classified (works as is; edit the ecosystem list) |
| `regions.md` | Your regions: players by group, what moves deals, data residency |
| `competitors/registry.yaml` | One entry per player (source of truth) |
| `tracking/watchlist.md` | The players you watch every week |
| `sources.md` | Where to look, in order, with search templates |
| `source-registry-template.csv` | The full source list the weekly sweep rotates through |

Run `pip install pyyaml && python scripts/build_competitor_pages.py` to validate the
registry and generate one profile page per player, an index and a CSV.

Rules: public sources only; every fact dated and linked or marked `[TO VERIFY]`;
competitor claims reported as theirs; ecosystem partners are never competitors.
