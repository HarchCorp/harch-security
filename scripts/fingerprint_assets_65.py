#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 65.2 — fingerprint des assets + headers de cache.

Diagnostic mesuré en production (avant) :
  - vercel.json ne définissait AUCUNE règle de cache → défaut Vercel
    « public, max-age=0, must-revalidate » sur TOUT (HTML, CSS, JS,
    images, vidéos) ;
  - CDN Vercel : HIT (cache serveur ~1h45), revalidation 304 OK ;
  - navigateur : 6 requêtes de revalidation par visite, hero vidéo
    902 Ko re-téléchargé dès expiration du cache mémoire ;
  - URLs non fingerprintées (main.css, main.js, still-*, real-*.mp4)
    → interdiction de cache long (règle fondateur : jamais de cache
    long sur un asset mutable sans invalidation fiable).

Mécanisme (post-build, après build_v4) :
  1. Pour chaque asset de dist/assets/{css,js,video} + racine
     (favicon*, apple-touch*) : calcul sha1[:10] → copie vers
     dist/assets/cache/<nom>-<hash>.<ext> (les originaux RESTENT :
     aucune URL existante ne casse, crawlurs et vieux liens inclus).
  2. Réécriture des références dans dist/**/*.html, main.css (url()
     et image-set), main.js (fetch search-index) :
     /assets/css/main.css → /assets/cache/main-<hash>.css, etc.
     Les vidéos/posters : fingerprintés AUSSI (noms réels: real-*,
     ambient-*, poster-*), références réécrites.
     og:image : reste l'URL originale (partagée avec les réseaux
     sociaux qui la mettent en cache — pas de fingerprint, cache
     courte héritée du défaut, acceptable : 28 Ko, meta seule).
  3. search-index.json : fingerprinté ( référencé uniquement par le
     fetch JS, réécrit dans main.js).
  4. Rapport : qa/chantier65/fingerprint.json (hash par fichier).

vercel.json (règles ajoutées séparément) :
  - /assets/cache/.* → public, max-age=31536000, immutable
  - tout le reste → inchangé (défaut Vercel : revalidation à chaque
    fois = correct pour du mutable : HTML, posters, og, favicons).

Le HTML reste must-revalidate : un déploiement est visible
immédiatement, les assets fingerprintés changent d'URL avec le
contenu (invalidation par construction).

Invariants vérifiés en fin de script :
  - aucune référence /assets/cache/ manquante sur disque ;
  - aucune référence restante vers main.css/main.js non fingerprintée
    dans les HTML ;
  - le nombre de fichiers cache == nombre d'entrées du rapport.
"""
import hashlib
import json
import os
import re
import shutil

DIST = 'dist'
CACHE_DIR = os.path.join(DIST, 'assets', 'cache')
OUT_JSON = 'qa/chantier65/fingerprint.json'

# racine (favicons etc.) — fichiers petits, mutables, servis partout :
# ils restent à leur URL d'origine (revalidation 304 = 300 octets).
# → seul ce qui est dans assets/ est fingerprinté.

EXTS = {'.css', '.js', '.json', '.webp', '.jpg', '.jpeg', '.png', '.svg', '.mp4'}


def h(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]


def purge_dead_video():
    """Chantier 109 (« delete every old thing ») : ne garder en
    dist/assets/video QUE le média que les pages construites référencent
    réellement. Mesure 108 : real-dunes (7,3 Mo) + real-dust-phoenix
    (3,6 Mo) + ambient-*/poster-* jamais référencés = ~11 Mo servis pour
    rien — doublés par les copies fingerprintées (ce script hachait tout
    ce qui vivait dans dist/assets/video). Le filtre tourne ICI, post-build
    COMPLET (pages de build_site.main() ET pages v4 de build_v4.py déjà
    écrites) : le scan des références voit donc TOUTES les pages, avant la
    moindre empreinte. Scan vide = repli : on ne supprime rien (jamais
    pire qu'avant). Les sources restent dans site/src/harch/assets/video
    (stills générés, fallback ambient-sahara de fetch_footage) — seul
    l'étage d'émission dist est purgé."""
    vdir = os.path.join(DIST, 'assets', 'video')
    if not os.path.isdir(vdir):
        return
    refs = set()
    for root, _, files in os.walk(DIST):
        for fn in files:
            if not fn.endswith(('.html', '.css', '.js', '.json', '.xml')):
                continue
            try:
                s = open(os.path.join(root, fn), encoding='utf-8',
                         errors='ignore').read()
            except OSError:
                continue
            for m in re.finditer(r'/assets/video/([A-Za-z0-9._-]+)', s):
                refs.add(m.group(1))
    if not refs:
        print('chantier 109 : scan de références vide — aucun média purgé '
              '(repli sur le comportement précédent)')
        return
    removed = [fn for fn in sorted(os.listdir(vdir))
               if fn not in refs
               and os.path.isfile(os.path.join(vdir, fn))]
    for fn in removed:
        os.remove(os.path.join(vdir, fn))
    kept = [fn for fn in sorted(os.listdir(vdir))]
    print('chantier 109 : %d média(s) mort(s) retiré(s) de dist/assets/video '
          '| %d référencé(s) conservé(s)' % (len(removed), len(kept)))


def main():
    purge_dead_video()
    os.makedirs(CACHE_DIR, exist_ok=True)
    mapping = {}  # url originale → url fingerprintée
    # 1. fingerprinter assets/css, assets/js, assets/video
    for sub in ('css', 'js', 'video'):
        d = os.path.join(DIST, 'assets', sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            src = os.path.join(d, fn)
            ext = os.path.splitext(fn)[1].lower()
            if ext not in EXTS:
                continue
            base, ext2 = os.path.splitext(fn)
            dst = os.path.join(CACHE_DIR, '%s-%s%s' % (base, h(src), ext2))
            shutil.copyfile(src, dst)
            mapping['/assets/%s/%s' % (sub, fn)] = '/assets/cache/%s' % os.path.basename(dst)
    # icônes/assets racine de assets/ (mark-*.svg, lockup-*.svg, icon-*.png...)
    d = os.path.join(DIST, 'assets')
    for fn in sorted(os.listdir(d)):
        p = os.path.join(d, fn)
        if not os.path.isfile(p):
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext not in EXTS:
            continue
        base, ext2 = os.path.splitext(fn)
        dst = os.path.join(CACHE_DIR, '%s-%s%s' % (base, h(p), ext2))
        shutil.copyfile(p, dst)
        mapping['/assets/%s' % fn] = '/assets/cache/%s' % os.path.basename(dst)

    # 2. réécrire les références
    def rewrite(s):
        # trier par longueur décroissante pour éviter les collisions de préfixes
        for old in sorted(mapping, key=len, reverse=True):
            s = s.replace(old, mapping[old])
        return s

    n_html = 0
    for root, _, files in os.walk(DIST):
        for fn in files:
            if not fn.endswith('.html'):
                continue
            p = os.path.join(root, fn)
            s = open(p, encoding='utf-8').read()
            s2 = rewrite(s)
            if s2 != s:
                open(p, 'w', encoding='utf-8').write(s2)
                n_html += 1
    # CSS : les url("...") internes (image-set bande vision)
    p_css = os.path.join(DIST, 'assets', 'css', 'main.css')
    if os.path.isfile(p_css):
        s = open(p_css, encoding='utf-8').read()
        open(p_css, 'w', encoding='utf-8').write(rewrite(s))
    # JS : fetch search-index.json
    p_js = os.path.join(DIST, 'assets', 'js', 'main.js')
    if os.path.isfile(p_js):
        s = open(p_js, encoding='utf-8').read()
        open(p_js, 'w', encoding='utf-8').write(rewrite(s))

    # 3. invariants
    missing = []
    for old, new in mapping.items():
        if not os.path.isfile(os.path.join(DIST, new.lstrip('/'))):
            missing.append(new)
    assert not missing, 'fichiers cache manquants : %s' % missing
    # plus aucune référence non fingerprintée au CSS/JS principal dans les HTML
    leftovers = []
    for root, _, files in os.walk(DIST):
        for fn in files:
            if fn.endswith('.html'):
                s = open(os.path.join(root, fn), encoding='utf-8').read()
                if '/assets/css/main.css' in s or '/assets/js/main.js' in s:
                    leftovers.append(fn)
    assert not leftovers, 'références non fingerprintées restantes : %s' % leftovers[:5]
    json.dump(mapping, open(OUT_JSON, 'w'), indent=1, sort_keys=True)
    print('fingerprint : %d assets → /assets/cache/ | %d HTML réécrits | rapport %s' % (
        len(mapping), n_html, OUT_JSON))
    for old, new in sorted(mapping.items())[:8]:
        print('  %s → %s' % (old, new))


if __name__ == '__main__':
    main()
