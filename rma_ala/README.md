# Real Madrid 1-2 Alavés · match replay reel

Game State 1080×1920 reel for Real Madrid v Alavés (LaLiga MD14, 28 Nov 2026, Santiago Bernabéu), built on the same three.js xG surface as the Chelsea v Man United reel in the repo root. Spike height is shot xG and colour is territory (Real ivory/gold, Alavés blue/white). It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob match 5868148 (Opta): the shot map, momentum, cards, the VAR call and team stats.

| Beat | | xG |
|---|---|---|
| 22' | GOAL · Toni Martínez (ALA), on the break | 0.13 |
| 34' | MISSED · Jude Bellingham (RMA) | 0.33 |
| 61' | GOAL · Ángel Pérez (ALA) | 0.81 |
| 69' | GOAL · Kylian Mbappé (RMA), from a corner | 0.09 |
| 84' | WOODWORK · Carlos Espí (RMA) | 0.07 |
| 86' | NO PENALTY · Bellingham's penalty overturned by VAR | |
| 88' | RED CARD · Bellingham, second yellow (simulation) | |
| 90+4' | MISSED · Carlos Espí (RMA) | 0.21 |

Full time: xG 1.93–1.26 · shots 24–8 · on target 7–2 · possession 74–26%.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5868148   # -> match_data.json (a saved .html page also works)
python -I build_data.py                                       # -> data.js
```

`index.html` loads `../three.min.js` and `../gs_logo.png` from the repo root. The crests are `logo_rma.png` (football-logos.cc) and `logo_ala.png` (rasterised from the Wikipedia SVG; football-logos.cc has no Alavés crest).

## Preview and render

Needs Playwright (Chromium) and ffmpeg (`imageio_ffmpeg` or ffmpeg on PATH).

```bash
python -I shot.py prev 60 218 575 864 1180         # preview single frames to prev/
python -I render_par.py frames 5                   # 5 parallel workers -> Real_Madrid_vs_Alaves_LaLiga_MD14_Reel.mp4 at 30 fps
```

1226 frames (40.9 s). Key frames: goals at 197 / 556 / 654, VAR 844, red card 899, full time 1034.
