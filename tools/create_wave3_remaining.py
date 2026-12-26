#!/usr/bin/env python3
"""Create the remaining names 2001-2379 in Amharic, Oromo, and Somali forms."""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/source/names.csv"
AMHARIC_OUT = ROOT / "docs/voice-read-aloud-3000-cut-marker"
LANG_ROOT = ROOT / "docs/language-variation"


def first_spelling(value: str) -> str:
    spelling = value.split()[0].strip()
    return spelling[:1].upper() + spelling[1:]


def batches(rows):
    start = 2001
    part = 21
    while rows:
        batch = rows[:100]
        rows = rows[100:]
        yield part, start, start + len(batch) - 1, batch
        part += 1
        start += len(batch)


def create_amharic(rows) -> None:
    AMHARIC_OUT.mkdir(parents=True, exist_ok=True)
    map_rows = []
    for part, start, end, batch in batches(rows):
        path = AMHARIC_OUT / f"part-{part:02d}-names-{start:04d}-{end:04d}.txt"
        lines = [
            "[CLAUDE VOICE INSTRUCTIONS — DO NOT READ THIS BRACKETED TEXT ALOUD]",
            "[Read each name exactly once, slowly and clearly. After every name, say exactly: “Cut marker. Cut marker.” Keep the same neutral voice, pitch, volume, pronunciation style, and pace. Do not change the pitch. Ignore every line enclosed in square brackets.]",
            f"[WAVE 03 — REMAINING NAMES — PART {part - 20:02d} — OVERALL PART {part:02d} — NAMES {start}-{end} — DO NOT READ THIS BRACKETED TEXT ALOUD]",
            "",
        ]
        for i, row in enumerate(batch):
            order = start + i
            lines.extend([row["geez"], "Cut marker. Cut marker.", ""])
            if i != len(batch) - 1 and (i + 1) % 10 == 0:
                lines.extend([
                    "[RESET CHECKPOINT — DO NOT READ THIS BRACKETED TEXT ALOUD. Keep exactly the same neutral voice, pitch, volume, pronunciation style, and pace. Continue slowly and clearly.]",
                    "",
                ])
            map_rows.append({
                "order": order, "wave": "03", "part": f"{part:02d}",
                "source_file": row["file"], "geez": row["geez"],
                "latin_spellings": row["latin_spellings"],
            })
        path.write_text("\n".join(lines), encoding="utf-8")
    with (ROOT / "docs/voice-read-aloud-3000-cut-marker-map.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(map_rows[0]))
        writer.writeheader()
        writer.writerows(map_rows)


def create_language(rows, folder: str, language: str) -> None:
    out = LANG_ROOT / folder
    out.mkdir(parents=True, exist_ok=True)
    for part, start, end, batch in batches(rows):
        path = out / f"part-{part:02d}-names-{start:04d}-{end:04d}.txt"
        lines = [
            f"[{language.upper()} LATIN TRANSCRIPTION — WAVE 03 — PART {part - 20:02d} — NAMES {start}-{end}]",
            f"[Practical {language}-Latin-compatible pronunciation spellings; not official legal transliterations.]",
            "[Format: order | source code | original Ge'ez | Latin spelling]",
            "",
        ]
        for i, row in enumerate(batch):
            order = start + i
            source_code = Path(row["file"]).stem
            lines.append(f"{order:04d} | {source_code:<5} | {row['geez']:<10} | {first_spelling(row['latin_spellings'])}")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    all_rows = list(csv.DictReader(SOURCE.open(encoding="utf-8-sig")))
    remaining = all_rows[2000:]
    if len(remaining) != 379:
        raise RuntimeError(f"Expected 379 remaining names, found {len(remaining)}")
    create_amharic(remaining)
    create_language(remaining, "Ormogn", "Oromo")
    create_language(remaining, "Somali", "Somali")
    print("Created 379 remaining names in Amharic, Oromo, and Somali formats")


if __name__ == "__main__":
    main()
