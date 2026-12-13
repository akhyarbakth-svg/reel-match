# Málaga 0-6 Barcelona · match replay reel

Game State 1080×1920 reel for Málaga v Barcelona (LaLiga MD16, 12 Dec 2026, La Rosaleda). It's built on the same three.js xG surface as the Chelsea v Man United reel in the repo root: spike height is shot xG and colour is territory. Barça's garnet and blue stripes are on the near (+x) end and Málaga's blue and white on the far end. There's no audio.

Data comes from FotMob (Opta): 28 shots, momentum and team stats. Per-shot xG adds up to the official totals (4.14–1.11, HT 2.26–0.29).

Beats: Fermín López 15' and 33', Raphinha 45+4' (P), Adrián Niño off the post 63', Gabriel Jesus 76' and 80', Adeyemi's 83' chance saved by Alfonso Herrero, and Adeyemi 85'.
The clock runs to 90+3. The reel is 1,235 frames (41 s at 30 fps).

## Build

```bash
python -I fetch_data.py "https://www.fotmob.com/matches/barcelona-vs-malaga/2tvf3f#5868167"   # -> match_data.json
python -I build_data.py                                                                       # -> data.js
```

## Preview and render

Needs Playwright (Chromium) and `imageio_ffmpeg`. Paths are relative to this folder.

```bash
python -I shot.py prev 60 182 460 651 912 975 1150   # preview single frames to prev/
python -I render_par.py frames 5 1235                # 5 parallel workers -> Malaga_vs_Barcelona_LaLiga_MD16_Reel.mp4
```
