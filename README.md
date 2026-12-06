# Barcelona 4-1 Celta Vigo · match replay reel

Game State 1080×1920 reel for Barcelona v Celta Vigo (LaLiga MD15, 5 Dec 2026, Spotify Camp Nou): a 3D xG surface in three.js where spike height is shot xG and colour is territory. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta): the shot map, momentum, cards, VAR calls and team stats. Crests from football-logos.cc.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5868154   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

The per-match choices (scorer names, the misses that get their own beat, the clock end) sit at the top of `build_data.py`. The team themes, insight copy and FT stats are in `index.html`.

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`.

```bash
python -I shot.py prev 60 544 1240                  # preview single frames to prev/
python -I render_par.py frames 5 1243               # 5 parallel workers -> MP4 at 30 fps (optional 4th arg: output path)
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f` (1243 frames, 41.4 s). You can also open it directly in a browser.
