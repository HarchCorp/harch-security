#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fetch_footage.py — build-time real-footage pipeline (Chantier 112 « Média »).

The repo carries NO binary footage for the real clips: the Vercel build
downloads the three documented Wikimedia sources (licenses verified in
docs/design/media-ledger-112.md) and encodes them exactly like the local
pipeline (cuts, grades, posters, stills + card/thumb variants). Locally,
existing files short-circuit each step, so
`python3 site/src/harch/build_v4.py` stays deterministic.

Sources (2026-12-13, Chantier 112 — remplacement complet du média désert):
- Unveiling IBM Quantum System Two.webm        CC BY 3.0  IBM Research  (hero)
- Fiber Optic Filament Tips (...).webm          CC BY 3.0  Jeffrey Beach (réseau)
- Building an IBM Quantum computer in hyperspeed.webm  CC BY 3.0 IBM Research (R&D)

Les trois clips remplacent les scènes v23 (phoenix/dunes/CNC), hors-sujet
pour une société de cryptographie post-quantique. Crédits pied de page
mis à jour dans template.py (CHANTIER 112).

The pipeline is idempotent: every output already present is skipped.
"""
import os
import shutil
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEO = os.path.join(HERE, "assets", "video")
CACHE = os.path.join(HERE, "assets", ".footage-cache")
UA = {"User-Agent": "HarchSecurity-site-build/1.0 (amine@harchcorp.com)"}

SOURCES = {
    "systemtwo.webm": ["https://upload.wikimedia.org/wikipedia/commons/1/13/Unveiling_IBM_Quantum_System_Two.webm",
                       "https://commons.wikimedia.org/wiki/Special:FilePath/Unveiling_IBM_Quantum_System_Two.webm"],
    "fiber.webm": ["https://upload.wikimedia.org/wikipedia/commons/7/77/Fiber_Optic_Filament_Tips_%28Free_to_Use_Stock_Video_Footage%29.webm",
                   "https://commons.wikimedia.org/wiki/Special:FilePath/Fiber_Optic_Filament_Tips_%28Free_to_Use_Stock_Video_Footage%29.webm"],
    "quantum.webm": ["https://upload.wikimedia.org/wikipedia/commons/a/ad/Building_an_IBM_Quantum_computer_in_hyperspeed.webm",
                     "https://commons.wikimedia.org/wiki/Special:FilePath/Building_an_IBM_Quantum_computer_in_hyperspeed.webm"],
}
import time as _time

# (source, output, start, seconds, vf grade) — grades sobres, palette du site
JOBS = [
    # IBM Quantum System Two — couloir sombre, dolly lent : le HERO home.
    ("systemtwo.webm", "real-systemtwo", 1, 12,
     "eq=brightness=-0.03:contrast=1.04:saturation=0.85"),
    # Fibre optique — macro bokeh doré/vert : la scène réseau.
    ("fiber.webm", "real-fiber", 2, 12,
     "eq=contrast=1.04:saturation=1.02"),
    # Assemblage d'un calculateur quantique en hyperspeed — la scène R&D.
    ("quantum.webm", "real-quantum", 2, 12,
     "eq=contrast=1.03:saturation=0.88"),
]

STILLS = {
    "real-systemtwo": [1.6, 4.2, 7.0, 9.8],
    "real-fiber": [2.4, 5.0, 7.6, 10.2],
    "real-quantum": [2.6, 5.2, 7.8, 10.4],
}
STILL_PREFIX = {"real-systemtwo": "still-systemtwo", "real-fiber": "still-fiber",
                "real-quantum": "still-quantum"}
STILL_VF_EXTRA = {}


def _ffmpeg_bin():
    """imageio-ffmpeg first (pip, Vercel), else system ffmpeg."""
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    for cand in ("ffmpeg", "/usr/bin/ffmpeg", "/usr/local/bin/ffmpeg"):
        if shutil.which(cand):
            return cand
    return None


def _download(name, urls):
    """Try each URL with backoff (Wikimedia 429 bursts), return local path."""
    dst = os.path.join(CACHE, name)
    if os.path.isfile(dst) and os.path.getsize(dst) > 100_000:
        return dst
    os.makedirs(CACHE, exist_ok=True)
    if isinstance(urls, str):
        urls = [urls]
    tmp = dst + ".part"
    last = None
    for attempt in range(4):
        for url in urls:
            try:
                print("footage: downloading %s (try %d)" % (name, attempt + 1))
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as f:
                    shutil.copyfileobj(r, f)
                if os.path.getsize(tmp) > 100_000:
                    os.replace(tmp, dst)
                    return dst
                last = RuntimeError("too small (%d bytes)" % os.path.getsize(tmp))
            except Exception as e:
                last = e
                print("footage: %s failed (%s)" % (url, str(e)[:80]))
        _time.sleep(6 * (attempt + 1))  # 6, 12, 18 s backoff
    raise RuntimeError("download %s failed: %s" % (name, last))


def _run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("ffmpeg failed: %s" % r.stderr[-400:])


def _placeholder(out_name):
    """Degraded fallback: reuse an ambient loop so hero paths never 404."""
    src = os.path.join(VIDEO, "ambient-sahara.mp4")
    for ext in (".mp4",):
        dst = os.path.join(VIDEO, out_name + ext)
        if not os.path.isfile(dst) and os.path.isfile(src):
            shutil.copyfile(src, dst)
            print("footage: WARN %s missing -> ambient placeholder" % out_name)


def ensure_real_footage():
    """Main entry: guarantee real-*.mp4 + posters exist."""
    os.makedirs(VIDEO, exist_ok=True)
    needed = False
    for _, out, _s, _d, _g in JOBS:
        if not os.path.isfile(os.path.join(VIDEO, out + ".mp4")):
            needed = True
    if not needed:
        return True

    ff = _ffmpeg_bin()
    if not ff:
        print("footage: no ffmpeg available — ambient placeholders")
        for _, out, _s, _d, _g in JOBS:
            _placeholder(out)
        return False

    try:
        for src_name, out, start, dur, grade in JOBS:
            mp4 = os.path.join(VIDEO, out + ".mp4")
            if os.path.isfile(mp4):
                continue
            src = _download(src_name, SOURCES[src_name])
            print("footage: encoding %s" % mp4)
            _run([ff, "-hide_banner", "-loglevel", "error", "-y",
                  "-ss", str(start), "-i", src, "-t", str(dur),
                  "-vf", "%s, scale=1280:720, format=yuv420p" % grade,
                  "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                  "-movflags", "+faststart", mp4])
            _run([ff, "-hide_banner", "-loglevel", "error", "-y",
                  "-ss", str(start + dur / 2), "-i", mp4, "-frames:v", "1",
                  "-vf", "crop=1152:720:(in_w-1152)/2:0", "-q:v", "5",
                  os.path.join(VIDEO, "poster-real-%s.jpg" % out.replace("real-", ""))])
        return True
    except Exception as e:
        print("footage: download/encode failed (%s) — placeholders" % str(e)[:120])
        for _, out, _s, _d, _g in JOBS:
            _placeholder(out)
        return False


def ensure_stills():
    """12 photographic stills for the cards + card/thumb WebP variants.

    Chantier 112 : les variantes -card (640×1134, portrait cover) et -thumb
    (480×300) sont générées ICI (PIL) — plus de binaires one-off v111 dans
    le dépôt ; le pipeline les recrée depuis les stills sources.
    """
    ok_any = any(os.path.isfile(os.path.join(VIDEO, "still-%s-01.jpg" % p))
                 for p in ("systemtwo", "fiber", "quantum"))
    if ok_any:
        return True
    ff = _ffmpeg_bin()
    if not ff:
        print("stills: no ffmpeg — cards fall back to ambient posters")
        return False
    try:
        for out, times in STILLS.items():
            mp4 = os.path.join(VIDEO, out + ".mp4")
            if not os.path.isfile(mp4):
                continue
            extra = STILL_VF_EXTRA.get(out, "")
            for i, t in enumerate(times, 1):
                dst = os.path.join(VIDEO, "%s-%02d.jpg" % (STILL_PREFIX[out], i))
                if os.path.isfile(dst):
                    continue
                _run([ff, "-hide_banner", "-loglevel", "error", "-y",
                      "-ss", str(t), "-i", mp4, "-frames:v", "1",
                      "-vf", "crop=1152:720:(in_w-1152)/2:0" + extra,
                      "-q:v", "5", dst])
        _still_variants()
        return True
    except Exception as e:
        print("stills: failed (%s)" % str(e)[:120])
        return False


def _still_variants():
    """-card.webp (640×1134 portrait cover) + -thumb.webp (480×300)."""
    try:
        from PIL import Image
    except Exception:
        print("stills: PIL absent — variantes webp ignorées")
        return
    for prefix in ("still-systemtwo", "still-fiber", "still-quantum"):
        for i in range(1, 5):
            jpg = os.path.join(VIDEO, "%s-%02d.jpg" % (prefix, i))
            if not os.path.isfile(jpg):
                continue
            card = os.path.join(VIDEO, "%s-%02d-card.webp" % (prefix, i))
            thumb = os.path.join(VIDEO, "%s-%02d-thumb.webp" % (prefix, i))
            try:
                im = Image.open(jpg).convert("RGB")
                # card : crop cover portrait 640×1134
                w, h = im.size
                cw = int(h * 640 / 1134)
                x = (w - cw) // 2
                c = im.crop((x, 0, x + cw, h)).resize((640, 1134), Image.LANCZOS)
                c.save(card, "WEBP", quality=80, method=6)
                # thumb : 480×300 cover
                th = int(w * 300 / h)
                t = im.resize((th, 300), Image.LANCZOS)
                if th < 480:
                    t = im.crop((0, 0, w, int(w * 300 / 480))).resize((480, 300), Image.LANCZOS)
                t.save(thumb, "WEBP", quality=78, method=6)
            except Exception as e:
                print("stills: variante %s échouée (%s)" % (prefix, str(e)[:60]))


if __name__ == "__main__":
    ok1 = ensure_real_footage()
    ok2 = ensure_stills()
    print("footage ready:", ok1, "stills ready:", ok2)
    sys.exit(0)
