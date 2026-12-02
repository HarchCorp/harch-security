#!/usr/bin/env python3
"""Extract and cluster URL structure from competitor sitemaps."""
import re, sys
from collections import Counter
from urllib.parse import urlparse

def extract_locs(path):
    with open(path, encoding='utf-8', errors='ignore') as f:
        data = f.read()
    return re.findall(r'<loc>(.*?)</loc>', data)

def path_of(url):
    p = urlparse(url)
    return p.path

def cluster(paths, label, depth=2):
    print(f"\n{'='*70}\n{label} — total URLs: {len(paths)}\n{'='*70}")
    # Cluster by first N path segments
    patterns = Counter()
    for p in paths:
        segs = [s for s in p.strip('/').split('/') if s]
        if not segs:
            patterns['/ (home)'] += 1
        else:
            key = '/' + '/'.join(segs[:depth])
            patterns[key] += 1
    for pat, count in patterns.most_common(60):
        print(f"  {count:5d}  {pat}")
    return patterns

if __name__ == '__main__':
    # PAN: extract en-US locs only
    pan = extract_locs('pan-sitemap.xml')
    pan_en = [u for u in pan if 'paloaltonetworks.com/' in u and '.com' in u.split('/')[2].replace('www.','')]
    # keep only .com (US) URLs
    pan_us = [u for u in pan if re.match(r'https://www\.paloaltonetworks\.com/', u)]
    pan_paths = [path_of(u) for u in pan_us]
    cluster(pan_paths, 'PALO ALTO NETWORKS (.com en-US)')

    # CF: en only (no locale prefix)
    cf = extract_locs('cf-sitemap.xml')
    cf_en = [u for u in cf if re.match(r'https://www\.cloudflare\.com/(?!es-|fr-|de-|it-|pt-|zh-|ja-|ko-|nl|tr|vi|id-|th-|pl-|ru-|sv-|ar-|he-)', u)]
    cf_paths = [path_of(u) for u in cf_en]
    cluster(cf_paths, 'CLOUDFLARE (en)')
