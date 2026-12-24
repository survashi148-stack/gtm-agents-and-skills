#!/usr/bin/env python3
"""Side-by-side view of the latest signals per region, for the weekly digest.

Usage: python agent/compare_regions.py runs/example-sharefile
Writes regions-compared.md in that folder.
"""
import json
import pathlib
import sys

CATS = ["regulation", "government", "vertical-demand", "competitor", "voice-of-market",
        "analyst", "market-news", "pricing", "subject-news"]


def latest(region_dir: pathlib.Path):
    runs = sorted(region_dir.glob("*/signals.json"))
    return json.loads(runs[-1].read_text(encoding="utf-8")) if runs else []


def main(root: str) -> None:
    base = pathlib.Path(root)
    regions = {d.name: latest(d) for d in sorted(base.iterdir()) if d.is_dir()}
    out = ["# Regions compared\n", "| Category | " + " | ".join(regions) + " |",
           "|---|" + "---|" * len(regions)]
    for cat in CATS:
        cells = []
        for sigs in regions.values():
            top = [s for s in sigs if s["category"] == cat][:2]
            cells.append("<br>".join(f"{s['priority']} {s['headline']}" for s in top) or "-")
        out.append(f"| {cat} | " + " | ".join(cells) + " |")
    out.append("\n## Top 3 per region\n")
    for name, sigs in regions.items():
        out.append(f"**{name}:** " + "; ".join(s["headline"] for s in sigs[:3]))
    (base / "regions-compared.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {base / 'regions-compared.md'}")


if __name__ == "__main__":
    main(sys.argv[1])
