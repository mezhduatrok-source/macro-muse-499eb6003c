"""Rule-based natural-language meal parser."""
from __future__ import annotations

import re
from typing import Dict, List, Tuple

from .foods import SERVING_GRAMS

NUMBER_WORDS = {
    "one": 1.0, "two": 2.0, "three": 3.0, "four": 4.0, "five": 5.0,
    "six": 6.0, "seven": 7.0, "eight": 8.0, "nine": 9.0, "ten": 10.0,
    "полтора": 1.5, "два": 2.0, "две": 2.0, "три": 3.0, "четыре": 4.0,
    "пять": 5.0, "пол": 0.5, "half": 0.5,
}

UNIT_WORDS = {"g", "gr", "gram", "grams", "г", "гр"}

_SPLIT_RE = re.compile(r"[,;]|\s+(?:and|и|plus|плюс)\s+", re.IGNORECASE)
_AMOUNT_RE = re.compile(r"^(\d+(?:\.\d+)?|\d+\s*/\s*\d+)$")


def _parse_amount(token: str) -> float | None:
    token = token.strip().lower()
    if token in NUMBER_WORDS:
        return NUMBER_WORDS[token]
    if "/" in token:
        try:
            num, den = token.split("/")
            return float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            return None
    m = _AMOUNT_RE.match(token)
    if m:
        try:
            return float(m.group(1))
        except ValueError:
            return None
    return None


def _normalize(token: str) -> str:
    token = token.strip().lower()
    if token.endswith("s") and len(token) > 3:
        token = token[:-1]
    return token


def parse_phrase(phrase: str) -> List[Tuple[str, float]]:
    tokens = phrase.replace("x", " ").split()
    amount = 1.0
    grams = False
    words: List[str] = []
    for tok in tokens:
        if tok in UNIT_WORDS:
            grams = True
            continue
        parsed = _parse_amount(tok)
        if parsed is not None and not words:
            amount = parsed
            continue
        words.append(_normalize(tok))
    if not words:
        return []
    name = " ".join(words)
    return [(name, amount, grams)]  # type: ignore[return-value]


def parse_text(text: str):
    results = []
    for phrase in _SPLIT_RE.split(text):
        phrase = phrase.strip()
        if not phrase:
            continue
        for name, amount, grams in parse_phrase(phrase):
            scale = amount
            if grams and name in SERVING_GRAMS:
                scale = amount / SERVING_GRAMS[name]
            results.append({"name": name, "scale": scale, "grams": grams})
    return results
