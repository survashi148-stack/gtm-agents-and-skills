"""Build competitor pages from context/competitors/registry.yaml.

Usage (from the folder that holds context/):
    pip install pyyaml
    python scripts/build_competitor_pages.py

Writes, in context/competitors/:
    <slug>.md     one profile page per competitor
    README.md     the landscape index, grouped by relationship and scope
    registry.csv  a flat table for spreadsheets and dashboards
and checks every entry against the rules in context/taxonomy.md.
"""
import csv
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = ROOT / "context" / "competitors"
REGISTRY = FOLDER / "registry.yaml"

RELATIONSHIPS = ["direct", "indirect", "complementary"]
SCOPES = ["horizontal", "vertical"]
RINGS = {1: "Ring 1 direct", 2: "Ring 2 suite or bundle", 3: "Ring 3 vertical incumbent",
         4: "Ring 4 local challenger", "ecosystem": "Ecosystem (not a competitor)"}
REGIONS = ["US", "UKI", "ANZ"]
PRESENCE = {"yes", "partial", "no", "unknown"}
OVERLAP = {"CP", "SFS", "FR", "ES", "WF", "VDR", "MFT"}
TIERS = {1: "Active tracking (weekly)", 2: "Monitor (monthly)", 3: "Reference (quarterly)"}
GENERATED = "<!-- Generated from registry.yaml by scripts/build_competitor_pages.py. Edit the registry, not this page. -->"


def check(c):
    errors = []
    for key in ["slug", "name", "relationship", "scope", "ring", "category", "regions", "tier", "checked"]:
        if key not in c:
            errors.append(f"missing {key}")
    if c.get("relationship") not in RELATIONSHIPS:
        errors.append(f"relationship {c.get('relationship')!r}")
    if c.get("scope") not in SCOPES:
        errors.append(f"scope {c.get('scope')!r}")
    if c.get("scope") == "vertical" and not c.get("vertical"):
        errors.append("vertical scope needs a vertical")
    if c.get("ring") not in RINGS:
        errors.append(f"ring {c.get('ring')!r}")
    if c.get("ring") == "ecosystem" and c.get("relationship") != "complementary":
        errors.append("ecosystem entries must be complementary")
    for r in REGIONS:
        p = (c.get("regions") or {}).get(r, {}).get("presence")
        if p not in PRESENCE:
            errors.append(f"region {r} presence {p!r}")
    bad = set(c.get("overlap") or []) - OVERLAP
    if bad:
        errors.append(f"overlap codes {sorted(bad)}")
    if c.get("tier") not in TIERS:
        errors.append(f"tier {c.get('tier')!r}")
    for m in c.get("recent_moves") or []:
        if not str(m.get("url", "")).startswith("http"):
            errors.append(f"move without source: {m.get('move')}")
    return errors


def region_cell(c, r):
    v = c["regions"][r]
    return v["presence"] + (f" ({v['note']})" if v.get("note") else "")


def page(c):
    lines = [GENERATED, "", f"# {c['name']}", "", c.get("one_liner", ""), ""]
    lines += [
        "| Field | Value |", "|---|---|",
        f"| Relationship to the product | {c['relationship']} |",
        f"| Scope | {c['scope']}" + (f" ({c['vertical']})" if c.get("vertical") else "") + " |",
        f"| Ring | {RINGS[c['ring']]} |",
        f"| Category | {c['category']} |",
        f"| Overlap | {', '.join(c.get('overlap') or []) or 'none'} |",
        f"| Owner | {c.get('owner', '[TO VERIFY]')} |",
        f"| HQ | {c.get('hq', '[TO VERIFY]')} |",
        f"| Tracking tier | {TIERS[c['tier']]} |",
        f"| In landscape review | {'yes' if c.get('in_landscape_doc') else 'no, added from agent research'} |",
        f"| Last checked | {c['checked']} |",
        "",
        "## Regions", "",
        "| Region | Presence |", "|---|---|",
    ]
    lines += [f"| {r} | {region_cell(c, r)} |" for r in REGIONS]
    lines += ["", f"Data residency: {c.get('data_residency', '[TO VERIFY]')}", "", "## Recent moves", ""]
    moves = sorted(c.get("recent_moves") or [], key=lambda m: str(m["date"]), reverse=True)
    if moves:
        lines += ["| Date | Move | Source |", "|---|---|---|"]
        lines += [f"| {m['date']} | {m['move']} | [link]({m['url']}) |" for m in moves]
    else:
        lines.append("None recorded. Run competitor-news-monitor for this player. [GAP]")
    if c.get("also"):
        lines += ["", "## Notes", "", c["also"]]
    lines += ["", "## Sources", ""] + [f"- {s}" for s in c.get("sources") or []]
    lines += ["", "## Battlecard", "",
              "Not written yet. Run battlecard-builder; it reads this page, taxonomy.md and regions.md.", ""]
    return "\n".join(lines)


def row_group(c):
    if c["category"] == "data-room" and c["scope"] == "horizontal":
        return "Data rooms"
    return c["scope"].title()


def count_table(items):
    groups = ["Horizontal", "Data rooms", "Vertical"]
    counts = {(g, rel): 0 for g in groups for rel in RELATIONSHIPS}
    for c in items:
        counts[(row_group(c), c["relationship"])] += 1
    lines = ["| | " + " | ".join(r.title() for r in RELATIONSHIPS) + " | Total |",
             "|---|" + "---|" * (len(RELATIONSHIPS) + 1)]
    for g in groups:
        row = [counts[(g, rel)] for rel in RELATIONSHIPS]
        lines.append(f"| {g} | " + " | ".join(map(str, row)) + f" | {sum(row)} |")
    tot = [sum(counts[(g, rel)] for g in groups) for rel in RELATIONSHIPS]
    lines.append("| Total | " + " | ".join(map(str, tot)) + f" | {sum(tot)} |")
    return lines


def index(items):
    doc = [c for c in items if c.get("in_landscape_doc")]
    extra = [c for c in items if not c.get("in_landscape_doc")]
    lines = [GENERATED, "", "# Competitor index", "",
             f"{len(items)} players: the {len(doc)} in the landscape review, plus {len(extra)} "
             "added from the agent's own research (marked +). Classification rules: [../taxonomy.md](../taxonomy.md). "
             "Regions: [../regions.md](../regions.md). Ecosystem partners are not competitors.", "",
             "## Landscape review set", ""]
    lines += count_table(doc)
    lines += ["", "## All players, including research additions", ""]
    lines += count_table(items)
    lines.append("")
    for rel in RELATIONSHIPS:
        for g in ["Horizontal", "Data rooms", "Vertical"]:
            group = [c for c in items if c["relationship"] == rel and row_group(c) == g]
            if not group:
                continue
            lines += [f"## {rel.title()}, {g.lower()}", "",
                      "| Player | Category | Vertical | US | UKI | ANZ | Tier |", "|---|---|---|---|---|---|---|"]
            for c in sorted(group, key=lambda c: (c["tier"], c["name"].lower())):
                mark = "" if c.get("in_landscape_doc") else " +"
                lines.append(f"| [{c['name']}]({c['slug']}.md){mark} | {c['category']} | {c.get('vertical') or '-'} | "
                             + " | ".join(c["regions"][r]["presence"] for r in REGIONS) + f" | {c['tier']} |")
            lines.append("")
    return "\n".join(lines)


def main():
    data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    items = data["competitors"]
    problems = {}
    seen = set()
    for c in items:
        errs = check(c)
        if c.get("slug") in seen:
            errs.append("duplicate slug")
        seen.add(c.get("slug"))
        if errs:
            problems[c.get("slug", "?")] = errs
    if problems:
        for slug, errs in problems.items():
            print(f"{slug}: {'; '.join(errs)}", file=sys.stderr)
        sys.exit(1)
    for c in items:
        (FOLDER / f"{c['slug']}.md").write_text(page(c), encoding="utf-8")
    (FOLDER / "README.md").write_text(index(items), encoding="utf-8")
    with (FOLDER / "registry.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["slug", "name", "relationship", "scope", "vertical", "ring", "category", "overlap",
                    "US", "UKI", "ANZ", "tier", "in_landscape_doc", "checked"])
        for c in items:
            w.writerow([c["slug"], c["name"], c["relationship"], c["scope"], c.get("vertical") or "",
                        c["ring"], c["category"], " ".join(c.get("overlap") or []),
                        *(c["regions"][r]["presence"] for r in REGIONS), c["tier"],
                        bool(c.get("in_landscape_doc")), c["checked"]])
    print(f"Wrote {len(items)} pages, README.md and registry.csv")


if __name__ == "__main__":
    main()
