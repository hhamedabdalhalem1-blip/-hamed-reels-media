# Hamed reel engine

Saved from the painting reels (parts 1 and 2, Dec 2026) so a new chat can continue without rebuilding.

## Reel (motion graphics on his voice)
- `reel/compose_template.html`: canvas page (1080x1920). Helpers sit above `// ---------- timeline` (chapter glows, HUD with step segments, cards, pills, chips, cutouts, emblem, wallStack, torchScene, comments box, follow card, synced captions with one gold word). Per reel, rewrite CH, END, drawMain/draw and buildSfx. `reel/compose_part1_reference.html` is the part 1 version (hook prepended, palm test, sander).
- `reel/render.js`: `node render.js preview t1,t2,...` writes stills to prev/, `node render.js sfx` writes sfx.json, `node render.js full` writes video_noaudio.mp4 at 30 fps. Needs puppeteer-core and Chrome at /usr/bin/google-chrome. Reads words.json (word timings) next to it; assets in `assets/` (fonts from `../fonts`, cut-out PNGs, photos).
- `scripts/sfxmix2.py`: synthesized SFX + ducking by the voice (+4 dB in gaps, -6 dB under speech) to mix_raw.wav. Then `alimiter=limit=0.84`, two-pass loudnorm -14 LUFS / -1.5 dBTP, mux AAC 256k.
- `scripts/cutout.py`: white-background product cutout (flood fill + grabCut). `seg.py`, `env.py`, `flat.py`, `align.py`: audio segmentation / level map / filler detection / DTW alignment helpers.

## Approved workflow
1. Voice: when he sends it already cut, light filter only (highpass 70, adeclick, afftdn nr 8, light de-ess), no cuts. Raw recordings: hamed-voice-clean skill.
2. Word timings: ElevenLabs creative_transcribe_audio (he picks the file), then creative_get_flow_run_status with the session id from the words.json URL path. Fix words: القصارة (not الإكسارة), الدهّين = the painter (person), يمعجنها.
3. His images: cut out backgrounds; photos as cards; missing steps drawn as vectors in his colours.
4. Preview contact sheet, fix, render full, mix, send for approval.
5. End card: big text «اكتب بالتعليقات «KEYWORD»» + what he gets. Caption first line = the same single ask. Hashtags include #عمان_الأردن. Run humanizer-ar-shami on captions.
6. Publish: push mp4 + cover to `reels/`, then Windsor.ai instagram create_video_post (with cover_url) + facebook_organic create_reel, or a cloud scheduled task at his time (best around 21:30 Amman). Give him the channel text for «رحلة التصميم والتنفيذ» (phone-only posting).
7. LinkDM (free plan: message template + link, no follow check, no PDF attachment): set up on the new reel via the built-in browser after it is published.
8. Lead magnet PDF: `pdf/table.html` + `pdf/pdf.js` (A4 single page, logo `pdf/logo_circle.png`, contact strip 0780016469, عمّان، الأردن – مدينة الحسين للأعمال). Host in `files/` and send the github.com/.../blob/main/files/... view link.
