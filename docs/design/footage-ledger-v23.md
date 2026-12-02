# Cinematic Footage Asset Ledger — v23 « Harmattan »

> Clips réels uniquement, sources Wikimedia Commons (licences vérifiées via
> l'API `extmetadata`, téléchargés le 2026-12-02, encodage
> `scripts/encode_footage_v23.py` : 1280×720 H.264 ~12 s + poster JPG).
> L'ancien registre Pexels (v18–v20) est archivé plus bas.

## HS-W-PHOENIX — Phoenix DustStorm (haboob au sol)

- **Source :** https://commons.wikimedia.org/wiki/File:Phoenix_DustStorm.webm
- **Licence :** CC BY 3.0 — commercial OK, attribution requise (crédit à placer
  si le clip est visible en tant que tel ; utilisés comme fonds vidéo avec
  regrade, crédit conservé ici dans le registre)
- **Résolution native :** 1920×1080, 17,4 s
- **Variantes web :** `real-sandstorm.mp4` (accueil) — cut 2–14 s,
  grade warm (sat .88, lift), 740 Ko
- **Rôle :** hero accueil — mur de poussière orange sur ville, plein cadre
- **Routes :** `/` (fr+en)

## HS-W-DUNES — Imperial Sand Dunes Recreation Area

- **Source :** https://commons.wikimedia.org/wiki/File:Imperial_Sand_Dunes_Recreation_Area_(28999837086).webm
- **Licence :** Domaine public
- **Résolution native :** 1920×1080
- **Variantes web :** `real-dunes.mp4` — cut 4–16 s, 4,3 Mo
- **Rôle :** hero produits — dunes de sable aériennes
- **Routes :** `/products` (hub)

## HS-W-CNC — CNC Plasma Cutting

- **Source :** https://commons.wikimedia.org/wiki/File:CNC_Plasma_Cutting.ogv
- **Licence :** CC0 (domaine public dédié)
- **Résolution native :** 528×304 (upscale 1280×720 à l'encodage ; usage en
  fond vidéo sous scrim, netteté non critique)
- **Variantes web :** `real-dust-phoenix.mp4` (join band) — cut 6–18 s, 1,9 Mo
- **Rôle :** bande « Join the mission » — atelier, plasma industrielle
- **Routes :** `/` (fr+en, section basse)

## Écarté

- **Godzilla Dust Storm** (1920×1080, PD) : boucle satellite avec **date
  « Jun 02 2020 » gravée dans l'image** — inutilisable en hero (déteint sur
  tous les cadres). Vérifié par extraction de frame + contrôle visuel.
- Clips Pexels v18–v20 : retirés du déploiement depuis la v21 (registre
  historique ci-dessous conservé pour la traçabilité des licences).

## Boucles d'ambiance générées (toujours actives)

`ambient-{sahara,earth,sky,dusk,night,terra,void}.mp4` (960×540, ~6 s,
`scripts/gen_ambient_videos.py`) restent utilisées pour les scènes des pages
internes sans héros réels. Aucune donnée externe, aucune licence.

## Photographic stills — v23 passes 9-15 (2026-12-02)

`still-dunes-01..04.jpg` (PD), `still-sand-01..04.jpg` (CC BY 3.0 — crédité
en pied de page), `still-cnc-01..04.jpg` (CC0) : 1152×720 (crop 16:10),
extraits des boucles ci-dessus via `scripts/extract_stills_v23.sh`
(unsharp léger sur CNC). Usages : cartes du rail produits (SCR-005), cartes
blog (SCR-009), vignettes des widgets blog. Le clip haboob a été regradé
(beige/brumeux, contrastes abaissés) ; l'affichage reste licencié par le
crédit mono en pied de page.
