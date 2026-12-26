#!/usr/bin/env python3
"""Create Wave 2 Oromo and Somali Latin name lists for names 1001-2000."""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs/voice-read-aloud-2000-cut-marker-map.csv"


def first_spelling(value: str) -> str:
    spelling = value.split()[0].strip()
    return spelling[:1].upper() + spelling[1:]


def create(language: str, folder: str, label: str) -> None:
    rows = list(csv.DictReader(MAP.open(encoding="utf-8-sig")))
    rows = [row for row in rows if 1001 <= int(row["order"]) <= 2000]
    if len(rows) != 1000:
        raise RuntimeError(f"Expected 1000 Wave 2 rows, found {len(rows)}")

    out = ROOT / "docs/language-variation" / folder
    out.mkdir(parents=True, exist_ok=True)
    for part_index in range(10):
        batch = rows[part_index * 100:(part_index + 1) * 100]
        start = 1001 + part_index * 100
        end = start + 99
        overall_part = 11 + part_index
        path = out / f"part-{overall_part:02d}-names-{start:04d}-{end:04d}.txt"
        lines = [
            f"[{language.upper()} LATIN TRANSCRIPTION — WAVE 02 — PART {part_index + 1:02d} OF 10 — NAMES {start}-{end}]",
            f"[Practical {label}-Latin-compatible pronunciation spellings; not official legal transliterations.]",
            "[Format: order | source code | original Ge'ez | Latin spelling]",
            "",
        ]
        for row in batch:
            order = int(row["order"])
            source_code = Path(row["source_file"]).stem
            latin = first_spelling(row["latin_spellings"])
            lines.append(f"{order:04d} | {source_code:<5} | {row['geez']:<10} | {latin}")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(path)


def main() -> None:
    create("Oromo", "Ormogn", "Oromo")
    create("Somali", "Somali", "Somali")


if __name__ == "__main__":
    main()
