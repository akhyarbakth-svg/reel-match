# Barcelona 2-1 Man City · match replay reel

Game State 1080×1920 reel for Barcelona v Manchester City (Champions League league phase MD6, 8 Dec 2026, Spotify Camp Nou). It uses the same 3D xG surface as the Chelsea v United reel in the repo root: spike height is shot xG, colour is territory (Barça garnet/blue stripes, City sky blue). There's no audio. Fonts are bundled in `fonts/` (Outfit for scores, clock, callouts and stats; Poppins for labels and copy; both SIL OFL), so the reel looks the same on any machine.

Beats: Joan García saves from Haaland (22'), Fermín López header 1-0 (34'), Haaland header 1-1 (73'), Raphinha 2-1 (78'), Joan García saves from Khusanov (90+2'). The clock runs to 90+3.

Data comes from FotMob (Opta) match 6106262: the shot map, momentum and team stats.

## Build

```bash
python -I fetch_data.py https://www.fotmob.com/match/6106262   # -> match_data.json
python -I build_data.py                                       # -> data.js
```

`fetch_data.py` matches the `__NEXT_DATA__` tag with any attributes, because FotMob now adds `crossorigin="anonymous"` to it.

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. The scripts point at `E:/Page Content/reel_bar_mci/`.

```bash
python -I shot.py prev 60 220 335 440 636 730 858 1060   # preview single frames to prev/
python -I render_par.py frames 5 1087                    # 5 parallel workers -> MP4 at 30 fps
```

The reel is 1087 frames (36.2 s): FT at frame 895.
