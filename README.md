# Deportivo 1-5 Barcelona · match replay reel

Game State 1080×1920 reel for Deportivo A Coruña v Barcelona (LaLiga MD14, 29 Nov 2026, Abanca-Riazor): a 3D xG surface in three.js where spike height is shot xG and colour is territory. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta): the shot map, momentum, cards, VAR calls and team stats. Barcelona are team `A` (attacking +x, nearest the camera); Deportivo, the home side, take the top row of the scoreboard and the left of the stats.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5868143   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

The per-match config (goal scorers, big-chance beats, stoppage time) is at the top of `build_data.py`. The insight-ticker copy and the FT stats row are in `index.html`.

## Preview and render

Needs Playwright (Chromium). `imageio_ffmpeg` is used if installed, otherwise `ffmpeg` on the PATH. Set `CHROMIUM_PATH` to point at a specific Chromium build.

```bash
python -I shot.py prev 60 1018 1250                 # preview single frames to prev/
python -I render_par.py frames 5 1258               # 5 parallel workers -> MP4 at 30 fps
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. You can also open it directly in a browser.
