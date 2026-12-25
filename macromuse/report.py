"""Markdown report generation."""
from __future__ import annotations

from typing import Dict, List

from .journal import recent_days, totals_for


def build_report(journal: Dict[str, List[dict]], goal: Dict[str, float], days: int = 7) -> str:
    lines = ["# Macro Muse report", "", "| Date | Calories | Protein | Carbs | Fat |", "| --- | --- | --- | --- | --- |"]
    grand = {"calories": 0.0, "protein": 0.0, "carbs": 0.0, "fat": 0.0}
    for day in recent_days(days):
        t = totals_for(journal, day)
        for key in grand:
            grand[key] += t[key]
        lines.append(
            f"| {day} | {t['calories']:.0f} | {t['protein']:.0f}g | {t['carbs']:.0f}g | {t['fat']:.0f}g |"
        )
    lines.append("")
    lines.append(
        f"**Average per day:** {grand['calories'] / days:.0f} kcal "
        f"(goal {goal.get('calories', 0):.0f} kcal)"
    )
    return "\n".join(lines) + "\n"
