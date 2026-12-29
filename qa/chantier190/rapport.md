# Chantier 190 — les six pages produit au niveau de la référence

29 déc. 2026 · la suite directe du 189 (les quatre pages). Même méthode : le scan A→Z
étendu aux six pages produit (Excel, feuilles « Scan Trident » + « Scan Harch » +
« Plan chantier 190 »), puis chaque page reçoit le module signature que la référence
possède et que nous n'avions pas — la mécanique copiée, la voix jamais.

## Ce qui a été fait

Six modules neufs (components/mocks/), tous sur la partition du score, tous
IO-gated, tous avec leur garde prefers-reduced-motion :

- **ModeSwitch** → /products/web-app-pentesting (190-a) — les deux modes
  cessent d'être deux brochures : UN tab (leur grammar role=tab y≈1363),
  l'encre glissante mesurée au DOM (ResizeObserver, 0,24s --ease-harch),
  la commande retapée par tab (useTypewriter, IO-gated), la fenêtre
  run/trace qui suit. CrossLinker monté (la page amirale était la seule
  sans cross-sell famille) + FAQ 4→6.
- **SlackMention** → /products/agents (190-b) — le band « one mention, a
  straight answer » : la mention, le beat de frappe 0,9s (une fois, jamais
  en boucle), la réponse structurée F-001/F-002 avec proof ✓ et retest
  failing — l'honnêteté jusque dans le mock.
- **ThreeCommands** → /products/agents (190-b) — le terminal « three
  commands, then ask your agent » : 3 commandes MCP, copy-to-clipboard
  avec confirmation 1,1s, la ligne finale typée. Rangée « Or file it as a
  ticket » + section D « How it starts ».
- **SigninReplay** → /products/black-box-pentest (190-c) — « Signs in,
  replays, proves it » devient trois fenêtres reliées par un hairline ;
  la fenêtre du milieu MARCHE : ses rangées s'encrent une à une (340ms,
  une fois, IO) — le passage « walks the app like one » joué au lieu de
  raconté.
- **RepoRoom** → /products/white-box-pentest (190-d) — « one place for
  everything in the repository » : arbre + code + le finding qui vit sur
  sa ligne, sélection de fichier, et l'état « walked — nothing filed »
  de première classe (les fichiers propres disent la vérité).
- **RoleToFix** → /products/cloud-security (190-e) — « from a read-only
  role to a merged fix » : l'accordéon maison (details, le grammar
  FaqBlock) qui marche UNE course concrète — le rôle read-only, la route
  rangée 01, le cut mergé, le retest qui tue la route au choke point.
- **AfterComment** → /products/pr-review (190-f) — « inside the product,
  after the comment » : trois beats sur barre de tabs nuit (the comment /
  the fix pushed / the recheck), le crossfade maison 0,24s, la 403 qui
  pulse une fois à l'entrée — le merge s'ouvre sur la preuve.

## La correction prise en vol (ronde VLM)

Le premier passage de AfterComment rendait le tab actif blanc sur la barre
SANS fond nuit — illisible sur la page claire derrière. La VLM l'a vu
(« the first tab is missing »), le DOM l'a confirmé (3 tabs, aria corrects,
text-acid-night sur fond transparent), le fix est une ligne : `bg-night` +
`rounded-t-[3px]` sur la barre. Deuxième passage VLM : TABS ok, DEFECTS
none. Mesurer avant de changer — le DOM prime, la capture aussi.

## QA

- tsc 0 erreur · build 56/56 statiques
- 12 captures (6 pages × 1440/390) : **0 erreur console, 0 px de
  débordement** sur les douze
- ronde VLM : 7 modules relus (ModeSwitch, SlackMention, ThreeCommands,
  SigninReplay, RepoRoom, RoleToFix, AfterComment) — 1 vrai défaut trouvé
  et corrigé (le fond de la barre de tabs) ; les autres findings étaient
  des artefacts de recadrage, réfutés au DOM (les boutons copy finissent à
  1110px < 1320px du bord du terminal ; scrollWidth 1440/390 exact)
- le piège du serveur orphelin (leçon du 180) est retombé une fois :
  kill du wrapper npx ≠ kill du next-server — EADDRINUSE attrapé, kill par
  le vrai PID, chunk CSS vérifié 200 avant toute mesure

## Dette laissée

Aucune nouvelle. Le ModeSwitch retape sa commande en boucle lente
(hold 4000 frames ≈ 66s) — assumé : la ligne reste lisible en continu.
Les six pages gardent leur Tour (scroll-spy) intact : les nouveaux
modules s'ajoutent à la grammaire, ils ne la remplacent pas.
