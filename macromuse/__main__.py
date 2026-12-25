"""Command line entry point for Macro Muse."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from . import __version__
from .foods import load_extra_foods, load_foods
from .journal import add_entry, load_journal, recent_days, save_journal, totals_for
from .parser import parse_text
from .report import build_report

CONFIG = Path("macromuse.json")


def _load_config() -> dict:
    if CONFIG.exists():
        return json.loads(CONFIG.read_text(encoding="utf-8"))
    return {"goal": {"calories": 2000, "protein": 120, "carbs": 220, "fat": 65}, "journal": "journal.json"}


def cmd_init(args: argparse.Namespace) -> int:
    goal = {"calories": args.goal, "protein": args.protein, "carbs": args.carbs, "fat": args.fat}
    config = _load_config()
    config["goal"] = goal
    config.setdefault("journal", "journal.json")
    config.setdefault("extra_foods", {})
    CONFIG.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"Saved goals: {goal['calories']} kcal/day")
    return 0


def cmd_log(args: argparse.Namespace) -> int:
    config = _load_config()
    foods = load_foods(load_extra_foods(CONFIG))
    journal_path = Path(config.get("journal", "journal.json"))
    journal = load_journal(journal_path)
    parsed = parse_text(args.text)
    if not parsed:
        print("No food recognised in that description.", file=sys.stderr)
        return 1
    for item in parsed:
        base = foods.get(item["name"])
        if not base:
            print(f"Unknown food: {item['name']}", file=sys.stderr)
            continue
        entry = {k: round(v * item["scale"], 1) for k, v in base.items()}
        entry["name"] = item["name"]
        entry["portion"] = round(item["scale"], 2)
        add_entry(journal, args.date, entry)
        print(f"+ {entry['name']} x{entry['portion']} ({entry['calories']:.0f} kcal)")
    save_journal(journal_path, journal)
    return 0


def cmd_day(args: argparse.Namespace) -> int:
    config = _load_config()
    day = date.today().isoformat() if args.date == "today" else args.date
    journal = load_journal(Path(config.get("journal", "journal.json")))
    totals = totals_for(journal, day)
    goal = config.get("goal", {})
    print(f"{day}: {totals['calories']:.0f} kcal (goal {goal.get('calories', 0):.0f})")
    print(f"  protein {totals['protein']:.0f}g | carbs {totals['carbs']:.0f}g | fat {totals['fat']:.0f}g")
    for entry in journal.get(day, []):
        print(f"  - {entry['name']} x{entry['portion']}: {entry['calories']:.0f} kcal")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    config = _load_config()
    journal = load_journal(Path(config.get("journal", "journal.json")))
    report = build_report(journal, config.get("goal", {}), args.days)
    Path(args.out).write_text(report, encoding="utf-8")
    print(f"Wrote {args.out}")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="macromuse", description="Calorie counter with a rule-based meal parser.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init", help="write macromuse.json with daily goals")
    init.add_argument("--goal", type=int, default=2000)
    init.add_argument("--protein", type=int, default=120)
    init.add_argument("--carbs", type=int, default=220)
    init.add_argument("--fat", type=int, default=65)
    init.set_defaults(func=cmd_init)
    log = sub.add_parser("log", help="parse a meal description and store it")
    log.add_argument("text")
    log.add_argument("--date", default=date.today().isoformat())
    log.set_defaults(func=cmd_log)
    day = sub.add_parser("day", help="show totals for a day")
    day.add_argument("--date", default="today")
    day.set_defaults(func=cmd_day)
    exp = sub.add_parser("export", help="write a Markdown report")
    exp.add_argument("--out", default="report.md")
    exp.add_argument("--days", type=int, default=7)
    exp.set_defaults(func=cmd_export)
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
