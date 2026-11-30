# Arsenal 2-2 Man City · match replay reel

Game State 1080×1920 reel for Arsenal v Manchester City (Premier League MD12, 29 Nov 2026, Emirates Stadium). It uses the same three.js xG surface as the Chelsea v United reel in the repo root. Arsenal (side A, red, gold halo) attack +x and City (side E, sky blue, white halo) attack −x.

Data comes from FotMob match 5795525 (Opta): the shot map, momentum, cards and team stats. FotMob doesn't log the stoppage-time VAR check, so that beat comes from the [Sky Sports report](https://www.skysports.com/football/arsenal-vs-manchester-city/report/559554). Gvardiol's goalbound header (90+6) hit Gyökeres's arm, and VAR ruled the contact "not deliberate" with the arm "tucked in". No penalty was given.

Beats: Timber saved (15'), Haaland 0–1 (34'), Havertz 1–1 (40'), Enzo 1–2 (48'), Gyökeres hits the post (63'), Gyökeres misses (69'), Timber 2–2 (83'), and VAR gives no penalty (90+6).

Arsenal's shots add up to 2.02 xG, but FotMob's official total is 1.95. The gap is Timber's 63' rebound off Gyökeres's post: Opta counts the two shots as one chance, 1−(1−0.30)(1−0.23) = 0.46. The rebound spike keeps its own 0.23, and the running xG tally adds only the extra 0.16. That way the scoreboard ends on the official 1.95.

## Build

From the repo root:

```bash
python -I fetch_data.py "https://www.fotmob.com/matches/manchester-city-vs-arsenal/2rhvvi#5795525" ars_mci   # -> ars_mci/match_data.json
python -I ars_mci/build_data.py                                                                              # -> ars_mci/data.js
```

`index.html` loads `../three.min.js` and `../gs_logo.png` from the repo root. Crests come from football-logos.cc (700×700).

## Preview and render

`shot.py` and `render_par.py` work unchanged. Point their page URL at `.../reel-match/ars_mci/index.html` and set the output name. The reel runs 1246 frames (41.5 s at 30 fps), and full time starts at frame 1054.

```bash
python -I render_par.py frames 5 1246
```
