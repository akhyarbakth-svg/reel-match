# Real Sociedad 0-4 Real Madrid · match replay reel

Game State 1080×1920 reel for Real Sociedad v Real Madrid (LaLiga MD23, brought forward to 2 Dec 2026, Anoeta). It uses the same three.js xG surface as the Chelsea v Man United reel: spike height is shot xG and colour is territory. It also shows the scoreboard, the momentum timeline and the full-time stats. There's no audio.

Data comes from FotMob (Opta): the shot map, momentum, cards and team stats. FotMob match 5868239.

- Real Sociedad (A, home) are blue and navy with a white trim. Real Madrid (E) are crest gold with a white halo.
- All four goals came at Madrid's attacking end (-x), so the camera turns half a turn (`ry = π - 0.82`) to keep that end nearest the viewer. The far-end "lift" now watches +x.
- No big chance went begging (Opta: 0 big chances missed), so the only non-goal beat is Vinícius's 17' shot, saved by Remiro. It breaks up a goalless first half.
- The clock runs to 90+3 (`END=93`).

Crests come from football-logos.cc (`logo_rso.png`, `logo_rma.png`).

## Build

```bash
python -I fetch_data.py "https://www.fotmob.com/matches/real-sociedad-vs-real-madrid/2g087q#5868239"   # -> match_data.json
python -I build_data.py                                                                              # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. Both scripts load this folder's `index.html`, wherever the folder lives.

```bash
python -I shot.py prev 60 190 475 1085            # preview single frames to prev/
python -I render_par.py frames 5 1090 [out.mp4]   # 5 parallel workers -> MP4 at 30 fps (1090 frames, 36.3 s)
```

Without an output path, `render_par.py` writes to `E:/Page Content/Videos/Game State-V15/Real_Sociedad_vs_Real_Madrid_LaLiga_Reel.mp4`.
