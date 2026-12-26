from pathlib import Path
import subprocess

source = Path("docs/TrimedRecord/Part_01/Part_01-cleaned-source.wav")
out_dir = Path("docs/TrimedRecord/Part_01/names_test10")
out_dir.mkdir(parents=True, exist_ok=True)

# Boundaries are inside the spoken name only; marker speech is outside each range.
clips = [
    (1, "n10", "ሃፍቶም", 0.00, 1.65),
    (2, "n16", "ዳኛቸው", 5.55, 7.18),
    (3, "n20", "ብሩክታዊት", 9.90, 11.08),
    (4, "n22", "በላይነህ", 13.72, 14.58),
    (5, "n28", "አርሴማ", 17.35, 18.10),
    (6, "n38", "አባይነሽ", 20.65, 21.55),
    (7, "n45", "ዙህራ", 24.02, 24.90),
    (8, "n46", "አባዲ", 27.62, 28.65),
    (9, "n48", "አድሐኖም", 31.28, 32.48),
    (10, "n49", "አድያም", 35.00, 36.08),
]

for order, source_id, geez, start, end in clips:
    output = out_dir / f"{order:03d}-{source_id}-{geez}.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(source), "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
            "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "1", str(output),
        ],
        check=True,
    )

print(f"Exported {len(clips)} clips to {out_dir}")
