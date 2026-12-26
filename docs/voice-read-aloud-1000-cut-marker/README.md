# 1,000-name recording set

Record one part at a time, from `part-01` through `part-10`. Save each part as its own WAV file so the recording stays manageable and the voice settings are easier to keep consistent.

- Read only the name and then say exactly: `Cut marker. Cut marker.`
- Do not read text inside square brackets. Those lines are silent checkpoints.
- At each checkpoint, keep the same voice, pitch, volume, pronunciation style, and pace. Do not change the pitch.
- Keep the source order. There are 1,000 unique names and no repeated source entries.
- Use `voice-read-aloud-1000-cut-marker-map.csv` later to match each cut to its original source filename.

Suggested save names:

`part-01.wav`, `part-02.wav`, …, `part-10.wav`

## After each recording

Save the WAV in `docs/VoiceOrginalRecord/` and tell me which part is ready. I will split it at the `Cut marker. Cut marker.` phrases, remove the markers and extra silence, and save the clips in `docs/TrimedRecord/` using the matching original name and source order.

For example, the clips from `part-02.wav` will be saved as numbered files beginning with names 101–200. The mapping file keeps the exact original source filename for every name.
