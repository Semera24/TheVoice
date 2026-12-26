#!/usr/bin/env python3
"""Create Somali-Latin-compatible name lists for all ten 100-name parts."""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs/voice-read-aloud-1000-cut-marker-map.csv"
OUT = ROOT / "docs/language-variation/Somali"

# Practical Somali-Latin-compatible spellings for the approved first test.
APPROVED_FIRST_21 = {
    1: "Haftom", 2: "Dagnachaw", 3: "Biruktawit", 4: "Belayneh",
    5: "Arsema", 6: "Abaynesh", 7: "Zuhra", 8: "Abadi",
    9: "Adhanom", 10: "Adiam", 11: "Afewerki", 12: "Akberet",
    13: "Ariam", 14: "Asfaha", 15: "Asgedom", 16: "Asmerat",
    17: "Asmerom", 18: "Atakilti", 19: "Asbeha", 20: "Aualom",
    21: "Awet",
}


def first_spelling(value: str) -> str:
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
            f"[SOMALI LATIN TRANSCRIPTION — PART {part:02d} — NAMES {start:03d}-{end:03d}]",
            "[Practical Somali-Latin-compatible pronunciation spellings; not official legal transliterations.]",
            "[Format: order | source code | original Ge'ez | Somali Latin]",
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
