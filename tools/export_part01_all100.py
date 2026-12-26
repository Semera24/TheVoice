#!/usr/bin/env python3
"""Export Part 01's 100 recorded names as individual WAV files."""

from pathlib import Path
import csv
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/TrimedRecord/Part_01/Part_01-cleaned-source.wav"
MAP = ROOT / "docs/voice-read-aloud-1000-cut-marker-map.csv"
OUT = ROOT / "docs/TrimedRecord/Part_01/names_001-100"

# Speech-only boundaries measured from the Part 01 recording. Small padding is
# added inside the surrounding pauses, never across a marker phrase.
BOUNDS = [
    (1.94,2.68),(6.44,6.90),(10.58,10.86),(14.26,14.46),(17.68,17.94),
    (20.86,21.50),(24.46,24.74),(28.18,28.50),(31.92,32.30),(35.66,36.04),
    (38.78,39.40),(42.52,42.94),(45.96,46.42),(49.34,49.70),(52.86,53.30),
    (56.34,56.90),(59.84,60.10),(63.60,64.18),(66.50,67.30),(70.55,71.25),
    (74.20,74.65),(77.30,77.70),(80.00,80.62),(82.38,83.16),(85.58,86.12),
    (88.46,89.10),(91.14,91.82),(93.44,94.12),(95.72,96.58),(98.26,98.98),
    (100.98,101.10),(103.50,103.98),(106.18,106.46),(108.60,109.08),(111.46,111.74),
    (113.90,114.36),(116.80,117.32),(119.34,119.84),(122.38,122.80),(124.60,125.30),
    (127.00,128.18),(129.62,131.44),(133.78,134.64),(136.90,137.64),(140.00,140.72),
    (142.80,143.50),(145.52,146.22),(148.22,148.98),(151.34,151.90),(153.88,154.55),
    (156.60,157.42),(159.32,159.98),(162.38,163.16),(165.40,165.98),(168.34,168.74),
    (170.86,171.46),(173.66,174.10),(176.50,176.76),(179.18,179.88),(181.60,182.66),
    (184.50,185.02),(187.72,188.42),(190.96,191.66),(194.44,195.20),(197.38,198.36),
    (200.00,201.20),(203.76,204.66),(206.92,207.78),(210.06,211.06),(213.60,214.30),
    (217.20,217.70),(220.00,221.14),(223.16,224.28),(227.22,227.62),(230.94,232.00),
    (233.50,234.30),(236.44,237.92),(240.00,240.88),(242.90,244.04),(246.26,247.44),
    (249.58,250.48),(253.20,253.90),(256.26,257.08),(259.72,259.98),(262.70,263.20),
    (265.46,265.94),(268.66,269.10),(271.46,271.90),(274.38,274.98),(277.20,277.70),
    (280.00,280.98),(283.20,283.54),(286.10,286.32),(288.84,289.24),(291.72,292.32),
    (294.54,294.96),(297.34,297.72),(300.00,300.74),(303.06,303.78),(305.84,306.50),
]


def main() -> None:
    rows = [r for r in csv.DictReader(MAP.open(encoding="utf-8-sig")) if r["part"] == "01"]
    if len(rows) != 100 or len(BOUNDS) != 100:
        raise RuntimeError(f"Expected 100 names and boundaries; got {len(rows)} and {len(BOUNDS)}")

    OUT.mkdir(parents=True, exist_ok=True)
    manifest = ["order,geez,start_sec,end_sec,duration_sec,file"]
    for row, (start, end) in zip(rows, BOUNDS):
        order = int(row["order"])
        geez = row["geez"]
        source_id = Path(row["source_file"]).stem
        output = OUT / f"{order:03d}-{source_id}-{geez}.wav"
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{start:.3f}", "-to", f"{end:.3f}", "-i", str(SOURCE),
            "-map", "0:a:0", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le",
            str(output),
        ], check=True)
        manifest.append(f"{order},{geez},{start:.3f},{end:.3f},{end-start:.3f},{output.name}")

    (OUT / "manifest.csv").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"Exported {len(rows)} clips to {OUT}")


if __name__ == "__main__":
    main()
