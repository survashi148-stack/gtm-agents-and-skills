#!/usr/bin/env python3
"""Market intelligence agent: feeds -> live research -> scored signals -> report.

Usage:
  python agent/mi_agent.py --profile profiles/example-sharefile --region anz
  python agent/mi_agent.py --profile profiles/example-sharefile --region us --mode digest
  python agent/mi_agent.py --profile profiles/example-sharefile --region uki --mode daily
  python agent/mi_agent.py --profile profiles/example-sharefile --region uki --dry-run

Credentials: `ant auth login` (or set ANTHROPIC_API_KEY). See README.md.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import email.utils
import json
import pathlib
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "claude-fable-5-2"  # the model used for the original UKI work; override with --model
FALLBACK_BETA = "server-side-fallback-2026-07-01"
COUNTRY_CODES = {"US": "US", "UKI": "GB", "ANZ": "AU"}

# Research is split into three passes so each one can search deeply.
RESEARCH_PASSES = {
    "regulation-government": (
        "Cover regulation, compliance and government policy: every law, rule, standard, "
        "consultation and government programme in the region context, plus any new ones. "
        "Confirm current status and dates on primary sources. Note flow-down duties to "
        "suppliers and any change in compliance cadence."
    ),
    "market-verticals": (
        "Cover market sizing (published estimates and bottom-up anchors such as firm "
        "counts), analyst and research-firm commentary, vertical demand signals for each "
        "priority vertical (consolidation, cyber incidents, technology surveys, staffing), "
        "and recent news about the subject itself in this region (launches, partners, "
        "vulnerabilities, customer stories, data residency)."
    ),
    "competitors-voice": (
        "Cover competitors in all four rings (direct, suite, vertical incumbent, local), "
        "their moves in the last 12 months in this region, pricing changes and review-site "
        "themes. Then cover voice of market: search Reddit and practitioner forums named in "
        "the region context for buyer pain points, workarounds and objections. Record themes "
        "and thread counts, never usernames."
    ),
}

SIGNAL_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["signals"],
    "properties": {
        "signals": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["id", "category", "headline", "detail", "date", "status",
                             "verticals", "implication", "direction", "scores", "sources"],
                "properties": {
                    "id": {"type": "string"},
                    "category": {"type": "string", "enum": [
                        "regulation", "government", "analyst", "market-news", "competitor",
                        "vertical-demand", "voice-of-market", "pricing", "subject-news"]},
                    "headline": {"type": "string"},
                    "detail": {"type": "string"},
                    "date": {"type": "string"},
                    "status": {"type": "string", "enum": [
                        "in-force", "commencing", "proposed", "event", "trend"]},
                    "verticals": {"type": "array", "items": {"type": "string"}},
                    "implication": {"type": "string"},
                    "direction": {"type": "string", "enum": ["tailwind", "headwind", "neutral"]},
                    "scores": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["impact", "urgency", "relevance", "evidence", "novelty"],
                        "properties": {k: {"type": "integer"} for k in
                                       ["impact", "urgency", "relevance", "evidence", "novelty"]},
                    },
                    "sources": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": ["title", "url", "tier"],
                            "properties": {"title": {"type": "string"},
                                           "url": {"type": "string"},
                                           "tier": {"type": "string"}},
                        },
                    },
                },
            },
        }
    },
}


# ---------------------------------------------------------------- helpers
def read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def load_yaml(path: pathlib.Path) -> dict:
    return yaml.safe_load(read(path)) or {}


def region_block_md(r: dict) -> str:
    lines = [f"**Countries:** {', '.join(r.get('countries', []))} · **Currencies:** "
             f"{', '.join(r.get('currencies', []))}"]
    regs = r.get("regulators", {})
    if regs:
        lines.append("**Regulators:** " + "; ".join(
            f"{k}: {', '.join(v)}" for k, v in regs.items() if v))
    if r.get("key_instruments"):
        lines.append("**Key instruments (last known status - re-verify each one):**")
        for k in r["key_instruments"]:
            lines.append(f"- {k.get('name')} - {k.get('status')} "
                         f"(last checked {k.get('last_checked') or 'never'}; "
                         f"primary source: {k.get('primary_source')})")
    for key, label in [("buyer_norms", "Buyer norms"), ("channels", "Channels"),
                       ("events", "Events and seasons")]:
        if r.get(key):
            lines.append(f"**{label}:** " + "; ".join(r[key]))
    if r.get("data_residency"):
        lines.append(f"**Data residency:** {r['data_residency']}")
    if r.get("verticals"):
        lines.append("**Priority verticals and triggers:**")
        for v in r["verticals"]:
            lines.append(f"- {v['name']}: {', '.join(v.get('triggers', []))}")
    return "\n".join(lines)


def fetch_feed(url: str, since: dt.datetime, limit: int = 15) -> list[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "market-intel-agent/0.1"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        root = ET.fromstring(resp.read())
    items = []
    # RSS <item> and Atom <entry> (Reddit serves Atom)
    atom = "{http://www.w3.org/2005/Atom}"
    for node in root.iter():
        if node.tag not in ("item", f"{atom}entry"):
            continue
        title = (node.findtext("title") or node.findtext(f"{atom}title") or "").strip()
        link = node.findtext("link") or ""
        if not link:
            el = node.find(f"{atom}link")
            link = el.get("href", "") if el is not None else ""
        raw_date = (node.findtext("pubDate") or node.findtext(f"{atom}updated")
                    or node.findtext(f"{atom}published") or "")
        when = None
        try:
            when = email.utils.parsedate_to_datetime(raw_date)
        except (TypeError, ValueError):
            try:
                when = dt.datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
            except ValueError:
                pass
        if when and when.tzinfo and when < since:
            continue
        items.append({"title": title, "url": link.strip(),
                      "date": when.date().isoformat() if when else "", "feed": url})
        if len(items) >= limit:
            break
    return items


def collect_feeds(feeds: list[str], days: int) -> tuple[list[dict], list[str]]:
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    leads, errors, seen = [], [], set()
    for url in feeds:
        try:
            for item in fetch_feed(url, since):
                key = item["url"] or item["title"]
                if key not in seen:
                    seen.add(key)
                    leads.append(item)
        except Exception as exc:  # a broken feed must not stop the run
            errors.append(f"{url} -> {type(exc).__name__}: {exc}")
    return leads, errors


def leads_md(leads: list[dict]) -> str:
    if not leads:
        return "_No feed leads this run; rely on live search._"
    return "\n".join(f"- {l['date']} · {l['title']} · {l['url']}" for l in leads[:80])


def priority(s: dict) -> float:
    sc = s["scores"]
    p = 0.30 * sc["impact"] + 0.25 * sc["urgency"] + 0.25 * sc["relevance"] + 0.20 * sc["evidence"]
    if sc["novelty"] >= 4:
        p *= 1.2
    return round(p, 1)


def last_signals(run_root: pathlib.Path, exclude: pathlib.Path) -> dict[str, dict]:
    runs = sorted(p for p in run_root.glob("*/signals.json") if p.parent != exclude)
    if not runs:
        return {}
    return {s["id"]: s for s in json.loads(read(runs[-1]))}


# ---------------------------------------------------------------- Claude calls
class Claude:
    def __init__(self, model: str, effort: str):
        import anthropic  # imported here so --dry-run works without the SDK
        self.client = anthropic.Anthropic()
        self.model, self.effort = model, effort
        self.usage: list[dict] = []

    def _stream(self, **kw):
        kw.setdefault("betas", [FALLBACK_BETA])
        kw.setdefault("fallbacks", "default")  # re-run on a fallback model if a request is declined
        with self.client.beta.messages.stream(model=self.model, max_tokens=64000, **kw) as s:
            msg = s.get_final_message()
        self.usage.append({"input": msg.usage.input_tokens, "output": msg.usage.output_tokens,
                           "model": msg.model, "stop": msg.stop_reason})
        if msg.stop_reason == "refusal":
            raise RuntimeError(f"Request declined: {getattr(msg, 'stop_details', None)}")
        return msg

    def research(self, system: str, task: str, country: str) -> str:
        tools = [
            {"type": "web_search_20260318", "name": "web_search", "max_uses": 20,
             "user_location": {"type": "approximate", "country": country}},
            {"type": "web_fetch_20260318", "name": "web_fetch", "max_uses": 12},
        ]
        messages = [{"role": "user", "content": task}]
        msg = None
        for _ in range(6):  # resume server-side tool loops that pause
            msg = self._stream(system=system, messages=messages, tools=tools,
                               output_config={"effort": self.effort})
            if msg.stop_reason != "pause_turn":
                break
            messages.append({"role": "assistant", "content": msg.content})
        return render_with_citations(msg)

    def score(self, system: str, notes: str) -> list[dict]:
        prompt = (
            "Turn these research notes into scored signals using the rubric below. One "
            "signal per distinct finding; keep every source URL from the notes; keep "
            "[TO VERIFY] markers; use stable ids (the instrument or event name).\n\n"
            + read(ROOT / "skills/signal-scoring/references/scoring-rubric.md")
            + "\n\n# Research notes\n\n" + notes)
        for attempt in range(2):
            msg = self._stream(system=system, messages=[{"role": "user", "content": prompt}],
                               output_config={"effort": "medium", "format": {
                                   "type": "json_schema", "schema": SIGNAL_SCHEMA}})
            if msg.stop_reason == "schema_enforcement_failed" and attempt == 0:
                continue
            text = "".join(b.text for b in msg.content if b.type == "text")
            return json.loads(text)["signals"]
        raise RuntimeError("Scoring output did not match the schema twice.")

    def write(self, system: str, task: str) -> str:
        msg = self._stream(system=system, messages=[{"role": "user", "content": task}],
                           output_config={"effort": self.effort})
        return "".join(b.text for b in msg.content if b.type == "text")


def render_with_citations(msg) -> str:
    out = []
    for block in msg.content:
        if block.type != "text":
            continue
        out.append(block.text)
        cites = getattr(block, "citations", None) or []
        links = {(c.url, getattr(c, "title", "") or c.url) for c in cites if getattr(c, "url", None)}
        if links:
            out.append(" " + " ".join(f"([{t}]({u}))" for u, t in sorted(links)))
    return "".join(out)


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profile", required=True, help="folder with company.yaml and regions/")
    ap.add_argument("--region", required=True, help="region file name, e.g. us, uki, anz")
    ap.add_argument("--mode", choices=["full", "digest", "daily"], default=None,
                    help="full report, weekly digest (new and changed signals), or daily alert")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--days", type=int, default=None, help="feed window (default 365 full, 31 digest)")
    ap.add_argument("--internal", nargs="*", default=[], help="internal files (keep them in private/)")
    ap.add_argument("--reports", nargs="*", default=[],
                    help="licensed analyst reports you downloaded (text or markdown), kept in private/")
    ap.add_argument("--out", default="runs", help="output root (git-ignored)")
    ap.add_argument("--dry-run", action="store_true", help="build prompts and pull feeds, no API calls")
    ap.add_argument("--no-feeds", action="store_true")
    a = ap.parse_args()

    profile = pathlib.Path(a.profile)
    company = load_yaml(profile / "company.yaml")
    region = load_yaml(profile / "regions" / f"{a.region.lower()}.yaml")
    mode = a.mode or company.get("default_mode", "full")
    days = a.days or {"full": 365, "digest": 7, "daily": 2}[mode]
    today = dt.date.today().isoformat()
    run_root = pathlib.Path(a.out) / profile.name / region["region"]
    run_dir = run_root / (today if mode == "full" else f"{today}-{mode}")
    run_dir.mkdir(parents=True, exist_ok=True)

    leads, feed_errors = ([], []) if a.no_feeds else collect_feeds(region.get("feeds", []), days)

    internal = "_None supplied. Use public sources only._"
    if a.internal:
        parts = [f"### {pathlib.Path(p).name}\n{read(pathlib.Path(p))[:40000]}" for p in a.internal]
        internal = ("Label every claim drawn from these as [INTERNAL]. This output is internal "
                    "and must not be published.\n\n" + "\n\n".join(parts))

    if a.reports:
        parts = [f"### {pathlib.Path(p).name}\n{read(pathlib.Path(p))[:40000]}" for p in a.reports]
        internal += ("\n\nLicensed third-party reports supplied by the user. Cite them as "
                     "[LICENSED: title], quote sparingly, and do not republish them.\n\n"
                     + "\n\n".join(parts))
    follow = company.get("follow", {})
    comps = company.get("competitors", {})
    output_spec = {
        "full": read(ROOT / "skills/intel-synthesis/references/report-template.md"),
        "digest": "A weekly digest: headline change, new signals, updated signals, 90-day "
                  "watch list, suggested actions for Marketing, Sales and Partners.",
        "daily": "A daily alert of at most 5 items: only signals with priority 4.0 or more "
                 "that are new since yesterday. If there are none, say 'No urgent signals today'.",
    }[mode]
    fill = {
        "subject": company["subject"], "one_liner": company["one_liner"].strip(),
        "region": region["region"], "countries": ", ".join(region.get("countries", [])),
        "mode_label": {"full": "Report", "digest": "Weekly Digest", "daily": "Daily Alert"}[mode],
        "today": today,
        "verticals": ", ".join(v["name"] for v in region.get("verticals", [])) or
                     ", ".join(company.get("verticals", [])),
        "region_block": region_block_md(region),
        "communities": ", ".join(f"r/{s}" for s in region.get("communities", {}).get("subreddits", [])),
        "feed_leads": leads_md(leads),
        "competitors": "\n".join(f"- **{k}:** {', '.join(v)}" for k, v in comps.items())
                       + ("\n\nAlso follow: " + "; ".join(
                           f"{k}: {', '.join(v)}" for k, v in follow.items()) if follow else ""),
        "internal_inputs": internal, "output_spec": output_spec,
    }
    system = read(ROOT / "prompts/master-prompt.md")
    for k, v in fill.items():
        system = system.replace("{{" + k + "}}", str(v))
    facts = "\n".join(f"- {f}" for f in company.get("public_facts", []))
    system += f"\n\n## Known public facts about {company['subject']} (re-verify)\n{facts}\n"
    (run_dir / "system-prompt.md").write_text(system, encoding="utf-8")
    (run_dir / "feed-leads.json").write_text(json.dumps(
        {"leads": leads, "errors": feed_errors}, indent=2), encoding="utf-8")

    print(f"Run folder: {run_dir}\nFeed leads: {len(leads)} ({len(feed_errors)} feeds failed)")
    if a.dry_run:
        print("Dry run: wrote system-prompt.md and feed-leads.json; no API calls made.")
        return 0

    claude = Claude(a.model, a.effort)
    country = COUNTRY_CODES.get(region["region"], "US")
    notes = []
    for name, focus in RESEARCH_PASSES.items():
        print(f"Researching: {name} ...")
        window = "the last 12 months" if mode == "full" else f"the last {days} days"
        if mode == "daily" and name != "regulation-government":
            focus += " Only report items published in the window; skip background."
        text = claude.research(system, (
            f"Research pass '{name}' for {region['region']}, focused on {window}. {focus}\n\n"
            "Write research notes, not the report: one bullet per finding with date, status "
            "and why it matters, and cite the page each finding came from."), country)
        (run_dir / f"notes-{name}.md").write_text(text, encoding="utf-8")
        notes.append(f"## {name}\n{text}")

    print("Scoring signals ...")
    signals = claude.score(system, "\n\n".join(notes))
    previous = last_signals(run_root, run_dir)
    for s in signals:
        s["region"] = region["region"]
        s["priority"] = priority(s)
        if previous:
            old = previous.get(s["id"])
            s["change"] = "new" if not old else ("updated" if old.get("detail") != s["detail"] else "unchanged")
    signals.sort(key=lambda s: s["priority"], reverse=True)
    (run_dir / "signals.json").write_text(json.dumps(signals, indent=2), encoding="utf-8")
    with open(run_dir / "signals.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["priority", "id", "category", "direction", "status", "date", "headline",
                    "implication", "change", "sources"])
        for s in signals:
            w.writerow([s["priority"], s["id"], s["category"], s["direction"], s["status"],
                        s["date"], s["headline"], s["implication"], s.get("change", ""),
                        " ".join(x["url"] for x in s["sources"])])

    print("Writing report ...")
    keep = signals if mode == "full" else [s for s in signals if s.get("change", "new") != "unchanged"]
    if mode == "daily":
        keep = [s for s in keep if s["priority"] >= 4.0][:5]
    report = claude.write(system, (
        f"Write the {fill['mode_label'].lower()} now, following section 7. Base it only on the "
        "scored signals and research notes below; keep every link.\n\n# Scored signals\n"
        + json.dumps(keep, indent=1) + "\n\n# Research notes\n" + "\n\n".join(notes)))
    (run_dir / f"{region['region'].lower()}-market-intelligence-{mode}.md").write_text(report, encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "agent/render_dashboard.py"), str(run_dir)], check=False)
    (run_dir / "email.md").write_text(
        f"Subject: {company['subject']} {region['region']} market intelligence - "
        f"{fill['mode_label']} - {today}\n\n" + report, encoding="utf-8")
    (run_dir / "run.json").write_text(json.dumps(
        {"model": a.model, "effort": a.effort, "mode": mode, "usage": claude.usage}, indent=2),
        encoding="utf-8")
    print(f"Done. Report and signal log are in {run_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
