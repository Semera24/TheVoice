#!/usr/bin/env python3
"""Create wave 02 voice-reading scripts for names 1001-2000."""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/source/names.csv"
OUT = ROOT / "docs/voice-read-aloud-2000-cut-marker"
MAP_OUT = ROOT / "docs/voice-read-aloud-2000-cut-marker-map.csv"


def main() -> None:
    rows = list(csv.DictReader(SOURCE.open(encoding="utf-8-sig")))
    if len(rows) < 2000:
        raise RuntimeError(f"The source list has only {len(rows)} names")

    wave1 = rows[:1000]
    wave2 = rows[1000:2000]
    if set(r["file"] for r in wave1) & set(r["file"] for r in wave2):
        raise RuntimeError("Wave 1 and wave 2 contain duplicate source files")
    if set(r["geez"] for r in wave1) & set(r["geez"] for r in wave2):
        raise RuntimeError("Wave 1 and wave 2 contain duplicate Ge'ez names")

    OUT.mkdir(parents=True, exist_ok=True)
    map_rows = []

    for part_index in range(10):
        batch = wave2[part_index * 100:(part_index + 1) * 100]
        start = 1001 + part_index * 100
        end = start + 99
        part_number = 11 + part_index
        path = OUT / f"part-{part_number:02d}-names-{start:04d}-{end:04d}.txt"

        lines = [
            "[CLAUDE VOICE INSTRUCTIONS — DO NOT READ THIS BRACKETED TEXT ALOUD]",
            "[Read each name exactly once, slowly and clearly. After every name, say exactly: “Cut marker. Cut marker.” Keep the same neutral voice, pitch, volume, pronunciation style, and pace. Do not change the pitch. Ignore every line enclosed in square brackets.]",
            f"[WAVE 02 — PART {part_index + 1:02d} OF 10 — OVERALL PART {part_number:02d} — NAMES {start}–{end} — DO NOT READ THIS BRACKETED TEXT ALOUD]",
            "",
        ]

        for offset, row in enumerate(batch):
            order = start + offset
            lines.extend([row["geez"], "Cut marker. Cut marker.", ""])
            map_rows.append({
                "order": order,
                "wave": "02",
                "part": f"{part_number:02d}",
                "source_file": row["file"],
                "geez": row["geez"],
                "latin_spellings": row["latin_spellings"],
            })
            if offset != 99 and (offset + 1) % 10 == 0:
                lines.extend([
                    "[RESET CHECKPOINT — DO NOT READ THIS BRACKETED TEXT ALOUD. Keep exactly the same neutral voice, pitch, volume, pronunciation style, and pace. Continue slowly and clearly.]",
                    "",
                ])

        path.write_text("\n".join(lines), encoding="utf-8")

    with MAP_OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["order", "wave", "part", "source_file", "geez", "latin_spellings"])
        writer.writeheader()
        writer.writerows(map_rows)

    print(f"Created {len(map_rows)} names in {OUT}")
    print(f"Created map {MAP_OUT}")


if __name__ == "__main__":
    main()
