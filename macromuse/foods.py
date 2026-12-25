"""Bundled nutrition table and lookup helpers."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

# Values are per serving unless a gram-based unit is supplied in the parser.
BASE_FOODS: Dict[str, Dict[str, float]] = {
    "egg": {"calories": 70, "protein": 6, "carbs": 1, "fat": 5},
    "toast": {"calories": 80, "protein": 3, "carbs": 15, "fat": 1},
    "bread": {"calories": 80, "protein": 3, "carbs": 15, "fat": 1},
    "coffee": {"calories": 2, "protein": 0, "carbs": 0, "fat": 0},
    "milk": {"calories": 120, "protein": 8, "carbs": 12, "fat": 5},
    "chicken": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
    "rice": {"calories": 205, "protein": 4, "carbs": 45, "fat": 0},
    "pasta": {"calories": 220, "protein": 8, "carbs": 43, "fat": 1},
    "apple": {"calories": 95, "protein": 0, "carbs": 25, "fat": 0},
    "banana": {"calories": 105, "protein": 1, "carbs": 27, "fat": 0},
    "yogurt": {"calories": 150, "protein": 9, "carbs": 12, "fat": 8},
    "cheese": {"calories": 110, "protein": 7, "carbs": 1, "fat": 9},
    "salad": {"calories": 40, "protein": 2, "carbs": 6, "fat": 1},
    "оао": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0},
    "яйцо": {"calories": 70, "protein": 6, "carbs": 1, "fat": 5},
    "яйца": {"calories": 70, "protein": 6, "carbs": 1, "fat": 5},
    "хлеб": {"calories": 80, "protein": 3, "carbs": 15, "fat": 1},
    "кофе": {"calories": 2, "protein": 0, "carbs": 0, "fat": 0},
    "курица": {"calories": 165, "protein": 31, "carbs": 0, "fat": 4},
    "рис": {"calories": 205, "protein": 4, "carbs": 45, "fat": 0},
}

# Grams per canonical serving for foods usually portioned by weight.
SERVING_GRAMS: Dict[str, float] = {
    "chicken": 150,
    "rice": 180,
    "курица": 150,
    "рис": 180,
}


def load_foods(extra_foods: Dict[str, Dict[str, float]] | None = None) -> Dict[str, Dict[str, float]]:
    foods = {name: dict(values) for name, values in BASE_FOODS.items()}
    for name, values in (extra_foods or {}).items():
        foods[name.strip().lower()] = {
            "calories": float(values.get("calories", 0)),
            "protein": float(values.get("protein", 0)),
            "carbs": float(values.get("carbs", 0)),
            "fat": float(values.get("fat", 0)),
        }
    return foods


def load_extra_foods(config_path: Path) -> Dict[str, Dict[str, float]]:
    if not config_path.exists():
        return {}
    data = json.loads(config_path.read_text(encoding="utf-8"))
    return data.get("extra_foods", {})
