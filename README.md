# Chelsea 2-0 Man United · match replay reel

Game State 1080×1920 reel for Chelsea v Manchester United (Premier League MD9, 31 Oct 2026, Stamford Bridge): a 3D xG surface in three.js where spike height is shot xG and colour is territory. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta): the shot map, momentum, cards, VAR calls and team stats.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/5795498   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`.

```bash
python -I shot.py prev 60 544 1240                  # preview single frames to prev/
python -I render_par.py frames 5 1245               # 5 parallel workers -> MP4 at 30 fps
```

`index.html` is deterministic per frame: `frame(f)` draws frame `f`. You can also open it directly in a browser.

---

# Arsenal 2-4 Real Madrid · match replay reel (`ars_rma/`)

The same Game State 1080×1920 reel for Arsenal v Real Madrid (Champions League league phase MD6, 9 Dec 2026, Emirates Stadium). All six goals came in the first half: Mbappé 2' and 19', Diomande 4', Ødegaard 13', Gyökeres 38', Bellingham 45+3'. The non-goal beats are Diomande's shot off the post (56'), Tzolis's 0.26 xG miss (63'), Raya's save from Mbappé (90+3') and Dowman's shot off the post (90+3'). Arsenal are side A (red, attacking +x, nearest the camera). Real Madrid are side E: crest gold leads, the territory is crest navy with a gold trim. The reel runs 1354 frames (about 45 s) and shares `three.min.js` and `gs_logo.png` with the root folder.

Data comes from FotMob match 6106258 (Opta). Crests come from football-logos.cc.

```bash
python -I fetch_data.py https://www.fotmob.com/match/6106258 ars_rma   # -> ars_rma/match_data.json
python -I ars_rma/build_data.py                                       # -> ars_rma/data.js
python -I shot.py prev file:///E:/Page%20Content/reel-match/ars_rma/index.html 120 380 1105 1300
python -I render_par.py frames 5 1354 file:///E:/Page%20Content/reel-match/ars_rma/index.html "E:/Page Content/Videos/Arsenal_vs_Real_Madrid_UCL_Reel.mp4"
```

`shot.py` and `render_par.py` now take an optional page URL (and, for `render_par.py`, an output path). Without one they render the Chelsea reel as before.
