import urllib.parse, urllib.request, json, re, sys, time
UA = {'User-Agent':'HarchSecurity-research/1.0'}
def api(params, retries=0):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    for attempt in range(retries+1):
        try:
            return json.load(urllib.request.urlopen(req, timeout=40))
        except urllib.error.HTTPError as e:
            print(f"HTTP {e.code} on {url[:120]}", file=sys.stderr)
            if attempt < retries:
                time.sleep(20); continue
            raise

def imageinfo_batch(titles):
    d = api({'action':'query','prop':'imageinfo','iiprop':'url|size|mime|extmetadata|duration',
             'titles':'|'.join(titles),'format':'json'})
    out = {}
    for pid, p in d['query']['pages'].items():
        t = p.get('title','?')
        if 'imageinfo' not in p: out[t]='MISSING'; continue
        ii = p['imageinfo'][0]; em = ii.get('extmetadata',{})
        def g(k): return em.get(k,{}).get('value','')
        out[t] = {'url': ii.get('url','').split('?')[0],
                  'descpage': ii.get('descriptionurl'),
                  'width': ii.get('width'), 'height': ii.get('height'),
                  'size': ii.get('size'), 'mime': ii.get('mime'),
                  'duration': ii.get('duration'),
                  'license': g('LicenseShortName') or g('LicenceShortName') or g('UsageTerms'),
                  'artist': re.sub('<[^>]+>','', g('Artist') or g('Author') or g('Credit') or '').strip(),
                  'desc': re.sub('<[^>]+>','', g('ImageDescription') or '')[:180]}
    return out

def gen_search(srsearch, limit=30):
    d = api({'action':'query','generator':'search','gsrsearch':srsearch,'gsrnamespace':'6',
             'gsrlimit':str(limit),'prop':'imageinfo',
             'iiprop':'url|size|mime|extmetadata|duration','format':'json'})
    out = {}
    for pid, p in d['query'].get('pages',{}).items():
        t = p.get('title','?')
        if 'imageinfo' not in p: continue
        ii = p['imageinfo'][0]; em = ii.get('extmetadata',{})
        def g(k): return em.get(k,{}).get('value','')
        out[t] = {'url': ii.get('url','').split('?')[0],
                  'width': ii.get('width'), 'height': ii.get('height'),
                  'mime': ii.get('mime'), 'size': ii.get('size'),
                  'duration': ii.get('duration'),
                  'license': g('LicenseShortName') or g('LicenceShortName') or g('UsageTerms'),
                  'artist': re.sub('<[^>]+>','', g('Artist') or g('Author') or g('Credit') or '').strip(),
                  'desc': re.sub('<[^>]+>','', g('ImageDescription') or '')[:180]}
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'verify':
        titles = json.load(open(sys.argv[2]))
        res = imageinfo_batch(titles)
    elif mode == 'search':
        res = gen_search(sys.argv[2], int(sys.argv[3]) if len(sys.argv)>3 else 30)
    json.dump(res, open(sys.argv[-1],'w'), indent=1, ensure_ascii=False)
    for t, v in res.items():
        if v == 'MISSING' or not isinstance(v, dict):
            print(f"--- {t} : MISSING"); continue
        print(f"--- {t}")
        print(f"    {v.get('width')}x{v.get('height')} | {v.get('mime')} | dur={v.get('duration')}s | lic={v.get('license')} | {v.get('artist','')[:50]}")
        print(f"    {v.get('url')}")
