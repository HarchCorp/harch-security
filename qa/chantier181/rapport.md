# Chantier 181 — le tournant Atlas : la lumière, les vrais médias, le business

**Mandat** (la voix du client, mot pour mot) : la console c'est « dégueulasse,
très moche, tout mal cadré » ; les écrans « IDOR1 / scan IP » partout « ça fait
trop vaisseau spatial, trop gamin, je déteste » ; le site « devient trop noir
et je déteste quand y a du noir partout » ; « y a pas assez d'illustrations,
je veux une vidéo en fond, des dessins qui bougent » ; « y a pas de logos
d'entreprises » ; « oublie pas derrière doit y avoir un vrai business…
construit un business autour de tout ça et vends-le ». Go big or nothing.

**Le verdict d'architecture** : le site était 100 % typographique — zéro
photographie, zéro `<img>`, 23 composants mocks nourris au corpus fictif
« Meridian », le tout sur une rampe noir/gris. La refonte est systémique,
pas cosmétique :

1. **Le design system v4 « Atlas »** (`app/globals.css`) — les contrats de
   classes tenus, les tokens retournés : le papier se réchauffe (#faf9f7), le
   noir pur devient bleu nuit (#0b1024 — jamais noir), l'accent graphite
   devient le **signal cobalt #2244ee** (famille : signal-2, deep, soft wash,
   violet, cyan, glow), l'échelle d'ombres passe à l'heure bleue. Couche
   média neuve : `.aurora` (deux plans de brume signal qui respirent),
   `.media-frame` (plaques photo arrondies + ombres chaudes), `.duo-tint`
   (duotone cobalt en deux intensités), `.photo-scrim`, `.glass` /
   `.glass-strong` / `.glass-dark`, `.logo-band` + `.logo-marquee`,
   `.rail-photo`, `.atlas-card`, `.pill-tag`, `.atlas-svg` (line-art bleu),
   `.offer-card`, `.compliance-chip`, `.num-badge`, `.kenburns`, `.text-aurora`.
   Boutons : les pills deviennent cobalt (hover + glow bleu), le mono
   `btn-primary` devient bleu à ombre bleue.
2. **La médiathèque réelle** (`public/media/`) — la photothèque créditéée de
   la v1 (94 fichiers : 9 industries, 9 catégories, héros, couvertures
   d'articles, interludes) rejoint le site Next + 5 boucles vidéo mp4 12 s
   encodées maison depuis Wikimedia Commons (fiber — ré-éclairée en bleu
   luminance 48→101, datacenter, systemtwo, serverroom[écartée], keyboard
   [écartée]), posters webp, registre `CREDITS.md` + `video/credits.json`.
   15 logos simples-icons CC0 ajoutés au dictionnaire (Kali Linux, Burp
   Suite, Metasploit, OWASP, HashiCorp, Cloudflare, PostgreSQL, NGINX…).
3. **L'accueil, refondu** (`app/page.tsx` + `components/home/*`) — le sol
   passe de nuit à papier ; le hero porte le titre bicolore (ligne 2 en
   dégradé signal→violet), une plaque photo réelle (patch panel, Ken Burns
   22 s) avec glass chip bleu, une chip vidéo fibre éclairée, puis la bande
   défilante des vraies surfaces de déploiement. Le kill-chain et les runs
   (les « mini-écrans » détestés) sont remplacés : « The whole chain, drawn »
   (grande scène SVG animée + 4 stations + photo « your data »), « Proof, not
   promises » (la scène du sceau + 3 formats + la porte du rapport échantillon),
   la grille **industries** (9 photos réelles → pages solutions), le rail
   **recherche** (3 articles, couvertures photo), la bande **frameworks**
   (OWASP WSTG, NIST SP 800-115, MITRE ATT&CK, SOC 2, HIPAA, PCI DSS, GDPR,
   NIS2), les **offres** — le business, construit : one-time from $4,900,
   continuous from $2,900/mo (featured), enterprise sur retenue — chacune
   honnête (« indicatif, scopé par surface, par écrit »). Le CTA final reste
   l'unique moment nuit du site, bleu-lit ; le **footer passe en papier**
   (l'arbre de fichiers re-créé pour le jour + glow signal). Ways, WaysCards,
   HeroCards, Proof, Runs : supprimés (5 fichiers morts).
4. **Le canon** : le corpus Meridian reste pour `/demo` (page produit assumée),
   mais ne habille plus aucune page marketing de l'accueil.

**QA** : tsc 0 · build 56/56 · `/` + 5 routes 200 · serveur tué par PID
(l'orphelin du 180 a servi l'ancien build aux chunks supprimés — consigné).
390 px : scrollWidth 390 exact, 0 erreur console · desktop 1440 : 0 px.
VLM (2 rondes, 12 captures) : hero desktop PASS (papier clair, cobalt, plaque
photo lisible, « le noir ne domine nulle part »), hero mobile PASS, ways /
industries / offres / CTA PASS. Corrigés en vol : chip fibre trop sombre
(vidéo ré-éclairée bleu), chip verre peu lisible (glass-strong + sous-texte
masqué < sm), labels SVG « the data »/« exposure » sur les fils (fil
parallèle supprimé, labels déplacés, fill en style inline), scrim renforcé
(0.58→0.8), légendes avec drop-shadow. 7/9 PASS au final, les 2 FAIL restants
sont des artefacts de tranches de scroll (cartes coupées par le bord du
viewport, titre sous le header collant) — recoupés au DOM : 0 collision.

**La dette ouverte** (prochains chantiers) : propager Atlas aux héros des
pages intérieures (les mocks y vivent encore — c'est le 182), les covers
photo des pages produits, l'announcement bar, le menu mobile, la course
mobile 390 sur toutes les routes, et resserrer le rythme vertical des
sections longues.
