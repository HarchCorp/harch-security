# Chantiers 152-160 — la reprise en main, section par section

La ronde de production a tranché : les modules ne parlaient pas, la chaîne se
chevauchait, la boucle manquait de logos, le menu débordait, le lab comptait
deux parties là où le reference en montre une. Neuf chantiers, un par section,
chacune vérifiée au DOM et à l'image avant le commit.

## Ce qui a changé

| # | Section | Avant | Après |
|---|---------|-------|-------|
| 152 | Les trois modules | dessins statiques, sans logique | machines animées : le cube aux prises, la route entre les niveaux, le portique qui scanne et retient |
| 153 | Le kill chain | textes superposés, gros carrés, écran « finding filed » | deux engagements qui alternent, tags à lignes de rappel, monde profond, une ligne par pas |
| 154 | L'operating loop | labels texte, pas de logos | trois niveaux, cube HARCH, les VRAIS logos (GitHub, GitLab, VS Code, Bitbucket, AWS, GCP, K8s, Terraform, Jira, Linear, Slack), cinq cas du reference |
| 155 | La navbar | 11 items en une colonne, ancrage à droite (débordement) | gauche→droite ancrée à la barre, 4+4 illustrés, contexte sample report, Research = page à elle (/lab) |
| 156 | Notes from the lab | ledger + bench (deux parties) | une carte : « Introducing Harch Harrier » + le banc en nombres, logos des modèles, marqué illustratif |
| 157 | Le donut CVSS | anneau plein pour 8.2 | 82% de la circonférence — l'anneau dit le score |
| 158 | Le wordmark | ASCII statique | HARCH SECURITY en grand, rampe gauche-droite, fluctuation sous le curseur |
| 159 | Les coutures | PixelBands statiques | les rangées de briques dérivent de ±7px, asynchrones |
| 160 | « Same bar » | absente de la home | trois objets carrés posés (l'œil qui lit, le périmètre écrit, le sceau SHA-256), à la place du reference |

## Les vérifications

- `next build` net ; `tsc --noEmit` net.
- 22 routes en 200 sur le serveur de production local.
- Zéro erreur console sur /, /platform, /lab, /report.
- Rondes VLM : modules 7-8.5/10 (deux passes de correction : z-order des dalles,
  portails d'entrée/sortie, anneau d'atterrissage), kill chain PASS après
  reprise de la géométrie des labels (chaque label sous son nœud, aucun rappel
  ne croise un texte), boucle 7/10 puis corrigée (marque 9 cellules sur la face
  supérieure du cube, nom sur plaque, logos plus contrastés), trust 8.5/10,
  wordmark 7/10 puis rampe adoucie.
- Mobile 390px : les trois cartes vérifiées au DOM (titre + description + 350px,
  zéro débordement horizontal) ; le rail vertical du kill chain et ses onglets
  de cas passent.
- Production vérifiée après déploiement : donut à 82% (dasharray 95.3/116.2),
  Research → /lab, logos présents, « the bench » et « the finding, filed »
  absents du HTML.

## Les limites, dites

- Les illustrations pixel du menu sont naïves par choix — le grammar du
  reference, « fait par un enfant avec des petits carrés ».
- Le banc Harrier porte des nombres du canon Meridian, marqués illustratifs :
  le format est réel, les chiffres appartiennent à la fiction cohérente du
  site — le jour où le lab mesure pour de vrai, la même table tiendra les
  vraies mesures.
- Azure n'a pas de logo libre dans simple-icons : la carte CLOUD porte AWS,
  Google Cloud, Kubernetes et Terraform.
