<div align="center">

# 🥗 Macro Muse

**Describe your meal. Get your macros.**

[![Version](https://img.shields.io/badge/version-v1.0.0-7C3AED?style=for-the-badge)](https://github.com/mezhduatrok-source/macro-muse-499eb6003c/releases/download/v1.0.0/release-499eb6003ca5.zip)
[![Format](https://img.shields.io/badge/format-ZIP-2563EB?style=for-the-badge)](https://github.com/mezhduatrok-source/macro-muse-499eb6003c/releases/download/v1.0.0/release-499eb6003ca5.zip)
[![Size](https://img.shields.io/badge/size-217_B-0F766E?style=for-the-badge)](https://github.com/mezhduatrok-source/macro-muse-499eb6003c/releases/download/v1.0.0/release-499eb6003ca5.zip)
[![License](https://img.shields.io/badge/license-MIT-22C55E?style=for-the-badge)](LICENSE)

[![Download](https://img.shields.io/badge/download-latest-2EA043?style=for-the-badge&logo=github&logoColor=white)](https://github.com/mezhduatrok-source/macro-muse-499eb6003c/releases/download/v1.0.0/release-499eb6003ca5.zip)

</div>

Macro Muse is a small, dependency-free calorie counter written in Python. Instead of hunting through dropdowns, you type what you ate — `2 eggs and a slice of toast` — and a bundled rule-based AI parser turns it into structured calories, protein, carbs and fat.

## ✨ Features

- **Natural-language meal parsing** — free text is tokenized, quantifiers are resolved (`two`, `half`, `2x`) and plural forms are folded to a canonical food name.
- **Transparent estimates** — every parsed item shows the matched food, portion multiplier and per-nutrient contribution, so nothing is a black box.
- **Daily journal with goals** — a single JSON journal tracks meals per day and compares totals against your calorie and macro targets.
- **Four tracked nutrients** — calories, protein, carbohydrates and fat, all stored per entry.
- **Markdown report export** — roll a day or a week into a readable summary file you can paste anywhere.
- **Zero dependencies** — pure standard library Python, one config file, one journal file.

## 🚀 Quick Start

Requirements: **Python 3.9 or newer**. There is nothing to install beyond the archive.

```bash
unzip release-499eb6003ca5.zip -d macro-muse
cd macro-muse
python -m macromuse init --goal 2100 --protein 130 --carbs 230 --fat 70
```

Log a meal with plain English:

```bash
python -m macromuse log "2 eggs, a slice of toast and coffee"
```

Inspect the day and export a report:

```bash
python -m macromuse day --date today
python -m macromuse export --out weekly.md --days 7
```

Configuration lives in `macromuse.json`:

```json
{
  "goal": { "calories": 2100, "protein": 130, "carbs": 230, "fat": 70 },
  "journal": "journal.json",
  "portion_unit": "serving"
}
```

> [!TIP]
> Put quantities first (`300 g chicken`, `1.5 cups rice`) — the parser reads numbers, fractions and number words in either English or Russian.

## 📥 Download

| File | Version | Size |
| --- | --- | --- |
| [release-499eb6003ca5.zip](https://github.com/mezhduatrok-source/macro-muse-499eb6003c/releases/download/v1.0.0/release-499eb6003ca5.zip) | v1.0.0 | 217 B |

<details><summary><b>Show SHA-256</b></summary>

```text
208ea694bbdf39d9564337e2b1fe37870e3e2a2e0596d2aef170376ffec2b030
```

</details>

## ❓ FAQ

<details><summary><b>How does the "AI" part work?</b></summary>

Macro Muse ships a deterministic parser: it splits a sentence into phrases, normalizes number words and units, then looks each food up in a bundled nutrition table and scales the portion. It runs offline and always produces the same output for the same input.
</details>

<details><summary><b>Where is my data stored?</b></summary>

Everything stays local. `macromuse.json` holds your goals and `journal.json` holds your entries — both live in the directory where you run the command. Delete them to start over.
</details>

<details><summary><b>Can I add foods that are missing?</b></summary>

Yes. Add an entry to the `extra_foods` map in `macromuse.json` with `calories`, `protein`, `carbs` and `fat` per serving; the parser picks it up on the next run.
</details>

<details><summary><b>Is this medical or dietary advice?</b></summary>

No. Estimates are approximate and meant for personal awareness only. Consult a qualified professional for anything health-related.
</details>

> [!NOTE]
> Macro Muse needs no network access and sends nothing anywhere.

---

<sub>Macro Muse is released under the MIT License. Built with the Python standard library.</sub>
