# Chantier 150 — performance measurements (Chromium headless, CPU-only raster — worst case)

Scripted 3s scroll at 16ms/step + 1s idle sample, per route. `interact150.py` + `perf150.py`.

| route | fps before→after | p95 frame gap | janky frames (>25ms) | worst gap | js heap |
|---|---|---|---|---|---|
| home | 37 → 49 | 50ms → 33ms | 43/110 → 29/147 | 100ms → 83ms | 10.2MB → 9.9MB |
| console-overview | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 11.7MB → 10.7MB |
| console-run | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 13.1MB → 13.4MB |
| console-case | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 14.5MB → 15.1MB |
| console-evidence | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 17.7MB → 18.5MB |
| console-scope | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 9.2MB → 9.4MB |
| platform | 60 → 60 | 17ms → 17ms | 0/181 → 0/181 | 17ms → 17ms | 9.0MB → 7.6MB |
| run-record | 60 → 60 | 17ms → 17ms | 1/180 → 0/181 | 33ms → 17ms | 10.7MB → 7.6MB |

Idle frame rate on `/`: **38 → 61 fps** (ambient animation cost eliminated — fields park offscreen/hidden/scrolling).
Click-to-paint latency on the overview CTA: **24.4 → 18.6 ms**.
Console errors / page errors / failed requests across 22 routes and the full interaction sweep (desktop + mobile): **0 → 0**.
No long tasks (>50ms) on any route, before or after — the win is frame pacing, not task elimination.
