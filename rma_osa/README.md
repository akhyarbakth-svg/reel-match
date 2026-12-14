# Real Madrid 5-0 Osasuna · match replay reel

Game State 1080×1920 reel for Real Madrid v Osasuna (LaLiga MD16, 13 Dec 2026, Santiago Bernabéu). It's built from the same three.js xG-surface template as the Chelsea v Man United reel in the repo root: spike height is shot xG and colour is territory. The scoreboard, momentum timeline and full-time stats are the same too, and there's no audio.

The data comes from FotMob (Opta): 36 shots, attacking momentum, events and team stats. Per-shot xG adds up to FotMob's official totals (HT 1.35–0.18, FT 3.90–0.93).

- Themes: Madrid crest gold leads with a white halo, and its territory is white/steel stripes with a gold trim line. Osasuna red leads with a navy halo, and its territory is red/deep-red stripes with a navy trim line.
- Beats (the clock holds and a callout shows): the five goals, plus the three biggest non-goals. Those are Güler 48' (0.33, saved by Herrera), Torró 49' (0.31, Osasuna's best chance) and Vinícius 74' (0.45, wide).
- Clock: it runs to 90+3. First-half stoppage was +1.

The folder is self-contained (three.min.js and gs_logo.png are copied in). The crests are the 700×700 PNGs from football-logos.cc.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5868168   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

## Preview and render

You need Playwright (Chromium) and `imageio_ffmpeg`. The scripts find `index.html` next to themselves, so the folder can live anywhere.

```bash
python -I shot.py prev 60 230 565 1195             # preview single frames to prev/
python -I render_par.py frames 5 1222              # 5 workers -> Real_Madrid_vs_Osasuna_LaLiga_MD16_Reel.mp4 (30 fps)
python -I render_par.py frames 5 1222 out.mp4      # or name the output
```

The reel is 1222 frames (40.7 s). FT is at frame 1030.
