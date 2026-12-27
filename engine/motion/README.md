# Approved motion style (2026-12-27, door frame reels)

Approved by Hamed as the default look and transition sound level for every later reel (reference: door-frame-part2.mp4).

Voice: dry.py (WPE + DeepFilterNet 0.5.6, removes room echo) -> cut.py (edit span limits per recording) -> level to -16 LUFS -> studio.py (warmth, presence, soft studio reverb at -15 dB).
Picture: build.py writes cap.json (word timings) and puts scenes.js into door-part1.html's helpers -> r.py `still t1,t2` for checks, `seg 0` + `seg 1` for the render (30 fps). Needs img/ with fonts (Tajawal), logo.png and the reel's photos.
Sound: sfx.py, then ffmpeg sidechaincompress: SFX volume=0.78, threshold=0.04, ratio=2.2, attack=5, release=160, impacts 0.24. Under speech the SFX sit around -34.6 dB RMS (p90) and at least 7 dB below the voice. Mix -14 LUFS, true peak under -1.5.
