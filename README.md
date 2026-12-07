# Atlético Madrid 5-6 Real Betis · match replay reel

Game State 1080×1920 reel for Atlético Madrid v Real Betis (LaLiga MD15, 6 Dec 2026, Riyadh Air Metropolitano): a 3D xG surface in three.js where spike height is shot xG and colour is territory (Atlético red, Betis green). It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

The 14 beats are the 11 goals, Baena's 0.40 xG chance saved by Vallés (14'), David's 0.37 xG miss (63') and the VAR penalty retake (80'), which Grimaldo scored at 81'. Ezzalzouli's 90+9' winner gets a WINNER callout.

Data comes from FotMob (Opta): the shot map, momentum, cards, VAR calls and team stats.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5868153   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. The scripts load the `index.html` next to them.

```bash
python -I shot.py prev 60 760 1585                  # preview single frames to prev/
python -I render_par.py frames 5 1591               # 5 parallel workers -> MP4 at 30 fps
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. You can also open it directly in a browser. The reel is 1591 frames (53 s); full time is at frame 1399.
