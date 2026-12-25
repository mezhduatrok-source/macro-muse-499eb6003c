"""Journal persistence and aggregation."""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List


def load_journal(path: Path) -> Dict[str, List[dict]]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_journal(path: Path, journal: Dict[str, List[dict]]) -> None:
    path.write_text(json.dumps(journal, indent=2, ensure_ascii=False), encoding="utf-8")


def add_entry(journal: Dict[str, List[dict]], day: str, entry: dict) -> None:
    journal.setdefault(day, []).append(entry)


def totals_for(journal: Dict[str, List[dict]], day: str) -> Dict[str, float]:
    total = {"calories": 0.0, "protein": 0.0, "carbs": 0.0, "fat": 0.0}
    for entry in journal.get(day, []):
        for key in total:
            total[key] += float(entry.get(key, 0))
    return total


def recent_days(days: int) -> List[str]:
    today = date.today()
    return [(today - timedelta(days=i)).isoformat() for i in range(days - 1, -1, -1)]
