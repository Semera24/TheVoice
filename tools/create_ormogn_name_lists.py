#!/usr/bin/env python3
"""Create practical Oromo-Latin name lists for all ten 100-name parts."""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs/voice-read-aloud-1000-cut-marker-map.csv"
OUT = ROOT / "docs/language-variation/Ormogn"

# These are the spellings approved in the first test file.
APPROVED_FIRST_21 = {
    1: "Haftoom", 2: "Daagnachaw", 3: "Biruktaawit", 4: "Balaayneh",
    5: "Arseema", 6: "Abaaynesh", 7: "Zuhra", 8: "Abaadi",
    9: "Adhaanom", 10: "Adyaam", 11: "Afewerki", 12: "Akbeeret",
    13: "Ariyaam", 14: "Asfaaha", 15: "Asgedom", 16: "Asmeret",
    17: "Asmerom", 18: "Atakilti", 19: "Atsbeha", 20: "Awaalom",
    21: "Awet",
}


def first_spelling(value: str) -> str:
    """Choose the first project spelling and capitalize it for a name list."""
    spelling = value.split()[0].strip()
    return spelling[:1].upper() + spelling[1:]


def main() -> None:
    rows = list(csv.DictReader(MAP.open(encoding="utf-8-sig")))
    rows = [row for row in rows if 1 <= int(row["order"]) <= 1000]
    if len(rows) != 1000:
        raise RuntimeError(f"Expected 1000 mapped names, found {len(rows)}")

    OUT.mkdir(parents=True, exist_ok=True)
    for part in range(1, 11):
        part_rows = [row for row in rows if int(row["part"]) == part]
        if len(part_rows) != 100:
            raise RuntimeError(f"Part {part:02d} has {len(part_rows)} rows, expected 100")
        start = int(part_rows[0]["order"])
        end = int(part_rows[-1]["order"])
        output = OUT / f"part-{part:02d}-names-{start:03d}-{end:03d}.txt"
        lines = [
            f"[OROMO LATIN TRANSCRIPTION — PART {part:02d} — NAMES {start:03d}-{end:03d}]",
            "[Practical pronunciation spellings; not official legal transliterations.]",
            "[Format: order | source code | original Ge'ez | Oromo Latin]",
            "",
        ]
        for row in part_rows:
            order = int(row["order"])
            source_code = Path(row["source_file"]).stem
            latin = APPROVED_FIRST_21.get(order, first_spelling(row["latin_spellings"]))
            lines.append(f"{order:03d} | {source_code:<5} | {row['geez']:<10} | {latin}")
        output.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(output)


if __name__ == "__main__":
    main()
