#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fetch_footage.py — build-time real-footage pipeline (v23 « Harmattan »).

The repo carries NO binary footage for the real clips: the Vercel build
downloads the three documented Wikimedia sources (licenses verified in
docs/design/footage-ledger-v23.md) and encodes them exactly like the local
pipeline (cuts, grades, posters, stills). Locally, existing files short-circuit
each step, so `python3 site/src/harch/build_v4.py` stays deterministic.

Sources (2026-12-02, ledger §HS-W-PHOENIX/DUNES/CNC):
- Phoenix_DustStorm.webm        CC BY 3.0  (credited in the site footer)
- Imperial_Sand_Dunes_...webm   Public domain
- CNC_Plasma_Cutting.ogv        CC0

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
UA = {"User-Agent": "HarchSecurity-site-build/1.0 (contact@harchsecurity.tech)"}

# direct upload URLs first (no redirect), Special:FilePath as fallback
SOURCES = {
    "phoenix.webm": ["https://upload.wikimedia.org/wikipedia/commons/7/70/Phoenix_DustStorm.webm",
                     "https://commons.wikimedia.org/wiki/Special:FilePath/Phoenix_DustStorm.webm"],
    "dunes.webm": ["https://upload.wikimedia.org/wikipedia/commons/2/20/Imperial_Sand_Dunes_Recreation_Area_%2828999837086%29.webm",
                   "https://commons.wikimedia.org/wiki/Special:FilePath/Imperial_Sand_Dunes_Recreation_Area_(28999837086).webm"],
    "cnc.ogv": ["https://upload.wikimedia.org/wikipedia/commons/d/d7/CNC_Plasma_Cutting.ogv",
                 "https://commons.wikimedia.org/wiki/Special:FilePath/CNC_Plasma_Cutting.ogv"],
}
import time as _time

# (source, output, start, seconds, vf grade) — mirrors the local encodes
JOBS = [
    ("phoenix.webm", "real-sandstorm", 2, 12,
     "eq=brightness=0.06:contrast=0.85:saturation=0.74, colorbalance=rs=0.05:gs=0.01:bs=-0.05"),
    ("dunes.webm", "real-dunes", 4, 12,
     "eq=brightness=-0.02:saturation=0.9:gamma=1.03, colorbalance=rs=0.02:bs=-0.02"),
    ("cnc.ogv", "real-dust-phoenix", 6, 12,
     "unsharp=5:5:0.9, eq=brightness=0.02:saturation=0.85"),
]

STILLS = {
    "real-dunes": [2.2, 4.6, 7.2, 9.6],
    "real-sandstorm": [3.0, 5.5, 8.0, 10.5],
    "real-dust-phoenix": [2.5, 5.0, 7.5, 10.0],
}
STILL_PREFIX = {"real-dunes": "still-dunes", "real-sandstorm": "still-sand",
                "real-dust-phoenix": "still-cnc"}
# CNC stills get a light sharpen (soft 528x304 source)
STILL_VF_EXTRA = {"real-dust-phoenix": ",unsharp=5:5:0.9"}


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
    """Main entry: guarantee real-*.mp4 + posters + still-*.jpg exist."""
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
    """12 photographic stills for the v23 cards (SCR-005/SCR-009)."""
    ok_any = any(os.path.isfile(os.path.join(VIDEO, "still-%s-01.jpg" % p))
                 for p in ("dunes", "sand", "cnc"))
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
        return True
    except Exception as e:
        print("stills: failed (%s)" % str(e)[:120])
        return False


if __name__ == "__main__":
    ok1 = ensure_real_footage()
    ok2 = ensure_stills()
    print("footage ready:", ok1, "stills ready:", ok2)
    sys.exit(0)
