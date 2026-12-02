> **OBSOLÈTE (v21 « Basalte », déc. 2026)** — le système film a été
> entièrement retiré : zéro vidéo déployée, assets supprimés du repo.
> Ce document reste pour l'historique des licences Pexels des clips
> utilisés jusqu'en v20.

# Cinematic Footage Asset Ledger

Real footage only — 16 clips, all genuine stock footage from Pexels (no AI-generated
video or imagery). Downloaded 2026-11-30, verified with ffprobe, re-encoded to two web
variants (large + 960) plus poster stills. Served lazy: poster first, video source
attached on view, one active clip per viewport.

License: Pexels License — free for commercial use, no attribution required.
Full terms: https://www.pexels.com/license/

Deployment: static generator (`site/src/harch/`), clips under `site/src/harch/assets/film/`.
Routing lives in `template.py` (`FILM_ROUTES`). Routes below are current as of the v18
clip swap: 12 clips in rotation, 4 retired from routes (kept in the library).

## v20 warm regrade (2026-12-02)

The v19 defocus re-encode left five active clips too dark or off-palette (near-black
posters on 2278095 lum 15 / 3141207 lum 2; deep teal on 3129671; saturated blue on
1085656). All five were re-graded with ffmpeg (gamma lift + warm color balance — real
color grading, footage unchanged in content) and their posters re-extracted from the
brightest warm frame. Residual blue on 1085656 (blue cables) and teal on 6754824
(circuit board) get a per-clip CSS finish (`main.css` — per-clip warm finish rules).
No routing changes in v20; license terms unaffected.

## HS-V4377018 — Drone Footage Of High Rise Buildings In The City

- **Pexels page:** https://www.pexels.com/video/drone-footage-of-high-rise-buildings-in-the-city-4377018/
- **Creator:** K (https://www.pexels.com/@kelly/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 24fps, 22s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** establishing aerial (sunset skyline)
- **Routes (v18):** /about; /partners (hub + all leaf pages); /industries (leaf pages — energy-utilities uses 6534500)
- **Poster:** re-extracted at t=21.0 (verified sharper)

## HS-V3129671 — Digital Projection Of Abstract Geometrical Lines

- **Pexels page:** https://www.pexels.com/video/digital-projection-of-abstract-geometrical-lines-3129671/
- **Creator:** Pressmaster (https://www.pexels.com/@pressmaster/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 30fps, 40s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** network topology motion (dark) — poster re-extracted at t=10 (cleanest geometric frame, fewest icons)
- **Routes (v19):** /products (hub + all leaf pages, motif)

## HS-V1085656 — Blue Colored Cables

- **Pexels page:** https://www.pexels.com/video/blue-colored-cables-1085656/
- **Creator:** Dima Krivoy (https://www.pexels.com/@dima-krivoy-413413/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 25fps, 24s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** server rack macro (blue)
- **Routes (v18):** /services (hub + all leaf pages, dim band)

## HS-V2278095 — Person Encoding in a Computer

- **Pexels page:** https://www.pexels.com/video/person-encoding-in-a-computer-2278095/
- **Creator:** Nino Souza (https://www.pexels.com/@ninosouza/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 1920x1080 @ 29.97fps, 55s
- **Web variants:** 1280.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** code editor (dark, typing) — DEFOCUSED v19: web variants re-encoded with gblur (sigma 7 hi / 5 lo) + eq (brightness -0.04, saturation 0.85) so no readable source code ever shows; poster re-extracted at t=14 from the defocused encode
- **Routes (v19):** /solutions (hub + all leaf pages); /blog (hub + posts); / (home film strip scene 1 — the code)

## HS-V2887463 — A Computer Monitor Flashing Digital Information

- **Pexels page:** https://www.pexels.com/video/a-computer-monitor-flashing-digital-information-2887463/
- **Creator:** Bedrijfsfilmspecialist.nl (https://www.pexels.com/@bedrijfsfilmspecialist-nl-1284006/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 1920x1080 @ 25fps, 10s
- **Web variants:** 1280.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** code screen (angled, blue)
- **Routes (v19):** retired from routes — replaced by the defocused 2278095 in home film strip scene 1 (poster read blurry/illegible per audit)

## HS-V11274341 — Close up of a Computer Screen with Javascript Code

- **Pexels page:** https://www.pexels.com/video/close-up-of-a-computer-screen-with-javascript-code-11274341/
- **Creator:** Raddy (https://www.pexels.com/@raddy-184979479/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 25fps, 28s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** code close-up (dark editor)
- **Retired from routes (v18):** bright static web-dev shot (kept in library)

## HS-V18382358 — Software developer

- **Pexels page:** https://www.pexels.com/video/software-developer-18382358/
- **Creator:** Milos Jevtic (https://www.pexels.com/@jevtajevtic7/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 25fps, 16s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** terminal work over shoulder (dark)
- **Routes (v18):** /careers only (Dell lid logo must stay cropped/graded)

## HS-V6754824 — Close up Shot of a Printed Circuit Board

- **Pexels page:** https://www.pexels.com/video/close-up-shot-of-a-printed-circuit-board-6754824/
- **Creator:** Tima Miroshnichenko (https://www.pexels.com/@tima-miroshnichenko/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 25fps, 19s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** circuit board macro (blue)
- **Routes (v18):** / (home film strip scene 2 — the estate)
- **Poster:** re-extracted at t=15.0 (verified sharper)

## HS-V3141207 — Digital Map Of Latitude And Longitude

- **Pexels page:** https://www.pexels.com/video/digital-map-of-latitude-and-longitude-3141207/
- **Creator:** Pressmaster (https://www.pexels.com/@pressmaster/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 25fps, 25s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** data grid flythrough (dark) — DEFOCUSED v19 (downscale-upscale bicubic + eq grade, no readable labels)
- **Routes (v19):** / (home hero); /resources (hub + glossary); /get-started

## HS-V3130284 — Digital Presentation Of Data And Information

- **Pexels page:** https://www.pexels.com/video/digital-presentation-of-data-and-information-3130284/
- **Creator:** Pressmaster (https://www.pexels.com/@pressmaster/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 30fps, 20s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** data particles (dark abstract) — DEFOCUSED v19 (downscale-upscale bicubic + eq grade; poster had readable JS `switch (errorCode)` — now unreadable)
- **Routes (v19):** /pricing

## HS-V38779108 — High-Tech Control Room in Action

- **Pexels page:** https://www.pexels.com/video/high-tech-control-room-in-action-38779108/
- **Creator:** Kiwi and Camera (https://www.pexels.com/@kiwi-and-camera-2158354883/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 1920x1080 @ 25fps, 14s
- **Web variants:** 1280.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** control room operator (screens)
- **Routes (v18):** / (home film strip scene 3 — the response); /newsroom; /support

## HS-V38779098 — High-Tech Control Room for Traffic Monitoring

- **Pexels page:** https://www.pexels.com/video/high-tech-control-room-for-traffic-monitoring-38779098/
- **Creator:** Kiwi and Camera (https://www.pexels.com/@kiwi-and-camera-2158354883/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 1920x1080 @ 25fps, 8s
- **Web variants:** 1280.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** monitoring wall operator
- **Retired from routes (v18):** visible "Connection failed" on screen — unacceptable for a security vendor (kept in library)

## HS-V6534500 — Drone Footage of a Nuclear Power Plant Beside the River

- **Pexels page:** https://www.pexels.com/video/drone-footage-of-a-nuclear-power-plant-beside-the-river-6534500/
- **Creator:** K (https://www.pexels.com/@kelly/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 24fps, 20s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** critical infrastructure aerial (dusk) — DEFOCUSED v19 (soft blur + grade; reads cinematic, not muddy)
- **Routes (v19):** /industries (hub)

## HS-V9339646 — Cell Tower on the Mountain

- **Pexels page:** https://www.pexels.com/video/cell-tower-on-the-mountain-9339646/
- **Creator:** K (https://www.pexels.com/@kelly/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 24fps, 78s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** telecom tower at dusk
- **Retired from routes (v18):** pastel haze fights the palette (kept in library)

## HS-V3038486 — Low Angle Footage Of Perspective Of A Modern Building

- **Pexels page:** https://www.pexels.com/video/low-angle-footage-of-perspective-of-a-modern-building-3038486/
- **Creator:** YIRION MINIFUL (https://www.pexels.com/@yirion-miniful-1249816/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 29.97fps, 10s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** brutalist facade low angle
- **Retired from routes (v18):** blown white sky (kept in library)

## HS-V19217898 — A dark hallway with a light on the ceiling

- **Pexels page:** https://www.pexels.com/video/a-dark-hallway-with-a-light-on-the-ceiling-19217898/
- **Creator:** Nino Souza (https://www.pexels.com/@ninosouza/)
- **Downloaded:** 2026-11-30
- **Native resolution:** 3840x2160 @ 29.97fps, 10s
- **Web variants:** 1920.mp4 + 960.mp4, poster-1920.jpg + poster-960.jpg
- **License:** Pexels License — commercial use: yes, attribution: not required
- **Restrictions:** Pexels License: free for commercial use, no attribution required; do not sell unaltered copies, do not imply endorsement by people/brands depicted
- **Role:** dark corridor (vault metaphor)
- **Routes (v18):** /contact; /terms; /privacy
