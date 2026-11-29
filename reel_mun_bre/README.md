# Man United 0-4 Brentford · match replay reel

This is a Game State 1080×1920 reel for Manchester United v Brentford (Premier League MD12, 28 Nov 2026, Old Trafford). It uses the same 3D xG surface as the Chelsea reel in the repo root. Spike height is shot xG and colour is territory. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

The data comes from FotMob (Opta), match 5795532: the shot map, momentum, cards and team stats.

## What's different from the Chelsea reel

- **Colours:** both clubs play in red, so United keep red with a white trim. Brentford take the bee from their crest: amber with black trim lines.
- **Camera:** it is turned round half a lap, so Brentford's attacking end, where all four goals came from, sits nearest the camera. United's far-end chances (the biggest is Dorgu's 0.37) stay under the scoreboard.
- **Story beats:** Amad saved (8'), Dorgu misses (18'), Wilson scores (19', 32'), Schade misses (73'), Ajer scores (82'), Cunha saved (90') and Schade scores (90+1'). The clock runs to 90+4.
- **xG scaling:** FotMob's per-shot xG for United adds up to 1.38 in the first half, but the official total is 1.34. `XGS` in `data.js` scales the live xG counter so it ends on the official HT and FT figures (2.39 for United, 2.43 for Brentford).
- **Shared assets:** `three.min.js`, `logo_mun.png` and `gs_logo.png` are loaded from the repo root. `logo_bre.png` comes from football-logos.cc.
- **Fonts:** if Agency FB, Bahnschrift and Consolas are missing, as on Linux, the page falls back to Oswald, Barlow Semi Condensed and JetBrains Mono when they're installed.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5795532   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

## Preview and render

You need Playwright (Chromium) and `imageio_ffmpeg`. To use a specific Chromium build, set `CHROMIUM=<path to chrome>`.

```bash
python -I shot.py prev 132 276 829 1215     # preview single frames to prev/
python -I render_par.py frames 4             # 4 parallel workers -> Man_United_vs_Brentford_PL_Reel.mp4 (30 fps, 1216 frames, 40.5 s)
```
