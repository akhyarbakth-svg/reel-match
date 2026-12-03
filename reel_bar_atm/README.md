# Barcelona 2-1 Atlético Madrid · match replay reel

Game State 1080×1920 reel for Barcelona v Atlético Madrid (LaLiga, FotMob round 23, Wed 2 Dec 2026, Spotify Camp Nou). It's the same three.js xG surface as the Chelsea v Man United reel in the repo root: spike height is shot xG, colour is territory (Barça blue and deep-blue stripes with a garnet trim line, Atlético red and white stripes with a navy trim line). It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta), match 5868237: the shot map, momentum, cards and team stats. The crests are FotMob's 192px team logos. For a sharper intro lockup, replace `logo_bar.png` and `logo_atm.png` with the 700px crests from football-logos.cc.

Beats (the clock holds on each one):

| clock | event | xG |
|---|---|---|
| 27' | Raphinha penalty, 1-0 | 0.79 |
| 43' | Le Normand header off the post | 0.17 |
| 50' | Lamine Yamal on the break, 2-0 | 0.17 |
| 63' | Raphinha saved by Oblak (Gordon's 0.20 also saved that minute) | 0.38 |
| 88' | Jonathan David, 2-1 | 0.08 |
| 90+6' | Adeyemi saved by Oblak | 0.43 |

Full time: xG 2.56–0.57, shots 13–10, on target 7–5, possession 57–43%.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/matches/barcelona-vs-atletico-madrid/2uc3ao   # -> match_data.json
python -I build_data.py                                                                     # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. Set `PW_CHROMIUM` to a Chromium binary if Playwright's bundled one isn't installed.

```bash
python -I shot.py prev 45 240 385 1000          # preview single frames to prev/
python -I render_par.py frames 5 1149           # 5 parallel workers -> Barcelona_vs_Atletico_Madrid_LaLiga_Reel.mp4 at 30 fps
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. 1149 frames (38.3 s); FT stats start at frame 957.
