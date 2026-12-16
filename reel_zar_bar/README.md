# Real Zaragoza 0-3 Barcelona · match replay reel

Game State 1080×1920 reel for Real Zaragoza v Barcelona (Copa del Rey, round of 32, 15 Dec 2026, Ibercaja Estadio): a 3D xG surface in three.js where spike height is shot xG and colour is territory. Zaragoza are royal and pale blue, from the white home shirt. Barcelona are garnet and blue stripes with a crest-gold trim. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Story: three Barça headers in the first half (Gabriel Jesus 7' and 42', Karim Adeyemi 12'), all assisted by João Cancelo, who was then sent off at 66' (straight red, abusive language). Against ten men Zaragoza took 10 shots to Barça's 3 in the second half (xG 0.56–0.11).

Data comes from FotMob (Opta): the shot map, momentum, cards and team stats.

FotMob's shot map has 12 of Zaragoza's 14 shots (0.65 of their 0.71 xG). The live scoreboard counters run on the shot map, then snap to the official totals at full time.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/1000025101   # -> match_data.json
python -I build_data.py                                          # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. Paths are relative to this folder.

```bash
python -I shot.py prev 60 125 430 665 900              # preview single frames to prev/
python -I render_par.py frames 5 1039                  # 5 parallel workers -> MP4 at 30 fps (1039 frames, ~34.6 s)
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. You can also open it directly in a browser.
