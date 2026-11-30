# Como 3-0 Juventus · match replay reel

Game State 1080×1920 reel for Como v Juventus (Serie A MD13, 29 Nov 2026, Stadio Sinigaglia): a 3D xG surface in three.js where spike height is shot xG and colour is territory (Como blue against Juve's black-and-white stripes). It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta): the shot map, momentum, cards, goals and team stats. Crests come from football-logos.cc. The Juventus J is recoloured white so it reads on the dark stage.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5749762   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

`build_data.py` holds the hand-picked beats (scorer names, Woltemade's 33' big chance, Kolo Muani's 5' red). `index.html` holds the insight-ticker copy and the FT stat rows.

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. Both scripts load `index.html` from their own folder.

```bash
python -I shot.py prev 60 118 440 640 1040          # preview single frames to prev/
python -I render_par.py frames 5 1074 [out.mp4]     # 5 parallel workers -> MP4 at 30 fps
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. You can also open it directly in a browser.
