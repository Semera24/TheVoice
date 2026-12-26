#!/usr/bin/env python3
"""Export the first 21 name-only clips from Part 01 using detected speech boundaries."""

from pathlib import Path
import csv
import subprocess


ROOT = Path(__file__).resolve().parents[1]
# The speech timestamps were measured after removing the original recording's
# 93-second leading silence, so they must be applied to the cleaned source.
SOURCE = ROOT / "docs/TrimedRecord/Part_01/Part_01-cleaned-source.wav"
MAP = ROOT / "docs/voice-read-aloud-1000-cut-marker-map.csv"
OUT = ROOT / "docs/TrimedRecord/Part_01/names_test21_fixed"

# The recording alternates: name, marker, marker. These are the first 21
# name speech blocks detected with silencedetect=noise=-45dB:d=0.18.
BOUNDS = [
    (0.000, 1.6765),
    (4.952562, 5.819875),
    (9.317458, 9.996729),
    (13.031958, 13.758375),
    (17.172958, 17.660771),
    (21.021938, 21.628125),
    (24.516792, 24.944167),
    (28.168646, 28.718167),
    (31.872667, 32.410667),
    (35.731625, 36.233021),
    (38.944813, 39.472583),
    (42.493313, 43.077125),
    (45.956625, 46.372083),
    (49.323917, 49.893125),
    (52.857625, 53.455708),
    (56.333667, 56.958875),
    (59.861688, 60.395792),
    (63.586563, 64.162708),
    (67.034667, 67.534417),
    (70.873667, 71.327292),
    (73.300438, 74.695417),
]


def main() -> None:
    rows = []
    with MAP.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["part"] == "01" and len(rows) < len(BOUNDS):
                rows.append(row)

    if len(rows) != len(BOUNDS):
        raise RuntimeError(f"Expected {len(BOUNDS)} part 01 rows, found {len(rows)}")

    OUT.mkdir(parents=True, exist_ok=True)
    manifest = ["order,geez,start_sec,end_sec,duration_sec,file"]

    for row, (start, end) in zip(rows, BOUNDS):
        order = int(row["order"])
        geez = row["geez"]
        source_id = Path(row["source_file"]).stem
        output = OUT / f"{order:03d}-{source_id}-{geez}.wav"
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{start:.6f}", "-to", f"{end:.6f}",
            "-i", str(SOURCE),
            "-map", "0:a:0", "-ac", "1", "-ar", "48000",
            "-c:a", "pcm_s16le", str(output),
        ]
        subprocess.run(cmd, check=True)
        manifest.append(f"{order},{geez},{start:.6f},{end:.6f},{end-start:.6f},{output.name}")

    (OUT / "manifest.csv").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"Exported {len(rows)} clips to {OUT}")


if __name__ == "__main__":
    main()
