# Prompt for Claude — split Part 01 into clean, correctly named WAV files

You are working inside this project folder:

`/Users/yonassayfu/TheProject/The Voice`

## Goal

Split the recorded Part 01 voice recording into 100 separate WAV files. Each output file must contain exactly one spoken name—no introduction, no outro, no `Cut marker` words, no part of the previous name, and no part of the next name.

The output files must be renamed according to the official Part 01 name order, not according to AI spelling recognition.

## Important recording pattern

The recording was made from a script where each name is followed by:

`Cut marker. Cut marker.`

The marker phrases are only editing guides. They must not be included in the final name files.

The recording may contain short pauses, but the final clips should have only a small natural silence before and after the name. Do not change the speaker's pitch, speed, volume, pronunciation, or voice. Do not normalize, stretch, denoise, or apply effects unless required only to remove accidental silence.

## Files and folders

Original recording:

`docs/VoiceOrginalRecord/Part_01.01.Audio 1.wav`

There is also a cleaned working copy that removes the long silence at the beginning:

`docs/TrimedRecord/Part_01/Part_01-cleaned-source.wav`

Inspect both files first. Do not assume their timelines are identical. If you use timestamps measured from the cleaned file, apply them to the cleaned file—not to the original file.

Official filename/order map:

`docs/voice-read-aloud-1000-cut-marker-map.csv`

Use the rows where `part` is `01`. The columns are:

- `order`: official number from 1 to 100
- `source_file`: source identifier such as `clips/n10.mp3`
- `geez`: exact Ge'ez name to use in the filename
- `latin_spellings`: reference spellings only; do not use these instead of the Ge'ez name

The reading script is here:

`docs/voice-read-aloud-1000-cut-marker/part-01-names-001-100.txt`

Previous experiments are here, but do not trust them as final output:

- `docs/TrimedRecord/Part_01/names_test10/`
- `docs/TrimedRecord/Part_01/names_test21_vad/`
- `docs/TrimedRecord/Part_01/names_test21_fixed/`
- `docs/TrimedRecord/Part_01/names_001-100/`

Create a new output folder so earlier tests are not overwritten:

`docs/TrimedRecord/Part_01/claude_test10/`

## Required method

1. Inspect the audio duration, sample rate, channels, and waveform/audio levels.
2. Transcribe or detect the repeated English marker phrase with timestamps.
3. Use the marker timestamps to find the name-only region between marker pairs.
4. Use the official CSV order for filenames. Do not let transcription spelling change the filenames.
5. Do not use a simple fixed-duration split. Names have different lengths.
6. Do not include the opening spoken instruction/introduction. The first output must begin with the first actual name, `ሃፍቶም`.
7. Do not include any `Cut marker` audio in a name clip.
8. Do not allow clips to overlap.
9. Keep the original recording untouched.

## First test — only 10 clips

Before processing all 100, export only names 1–10 to:

`docs/TrimedRecord/Part_01/claude_test10/`

Use exactly these filenames:

```text
001-n10-ሃፍቶም.wav
002-n16-ዳኛቸው.wav
003-n20-ብሩክታዊት.wav
004-n22-በላይነህ.wav
005-n28-አርሴማ.wav
006-n38-አባይነሽ.wav
007-n45-ዙህራ.wav
008-n46-አባዲ.wav
009-n48-አድሐኖም.wav
010-n49-አድያም.wav
```

After exporting the test, verify each file technically and by transcription/playback:

- it is not silent;
- it contains one name only;
- it contains no `Cut marker` or `marker` words;
- it contains no opening introduction;
- it does not contain audio from the previous or next name;
- it has normal duration and natural boundaries;
- it remains mono WAV at 48 kHz if the source is 48 kHz.

Create:

`docs/TrimedRecord/Part_01/claude_test10/manifest.csv`

with columns:

`order,source_file,geez,start_seconds,end_seconds,duration_seconds,output_file`

Do not process names 11–100 yet. First report the test folder, the detected boundaries, and any uncertainty in the first 10 clips so I can listen to them.

## After the test is approved

Only after the first 10 clips are confirmed, process names 1–100 into:

`docs/TrimedRecord/Part_01/claude_names_001-100/`

Use the exact official CSV order and Ge'ez filenames. Create a complete `manifest.csv`. Do not overwrite the original audio or any previous test folder.

## Final response format

Report:

1. Which source file and timeline you used.
2. How you detected the marker boundaries.
3. The test output folder.
4. The manifest path.
5. Whether each test file is non-silent.
6. Any clips that need human listening before the full 100-file export.
