# v25-modules.md — modules interactifs (concepts, chantier 83)

> Concepts des démonstrations et visualisations cryptographiques. Règle
> fondatrice : **les modules reflètent les capacités RÉELLES des chantiers
> 77–81** — ils ne lisent QUE des artefacts réels de harch-tsf (exemples
> témoins du registry, dataset lab). Aucune donnée inventée, aucun état promu,
> aucun vocabulaire d'exécution. Implémentation : préversion au chantier 84
> (ancrage + pages), enrichissement au 85 (Interactive Product Experience).

## 0. Contrat commun (tous modules)

1. **Source affichée** : chaque module porte une méta mono — dataset lab
   / example witness + date + `id` de l'artefact harch-tsf consommé.
2. **Lecture seule** : aucun module n'écrit, n'appelle la plateforme —
   visualisation d'artefacts enregistrés (run enregistré, statut « recorded
   run · demonstration »).
3. **États non promus** : confirmed = badge olive plein, potential = taupe
   pointillé, inferred = sable italique — jamais fusionnés (mur 78/80
   rendu visuel).
4. **Bande honnêteté** : « laboratory dataset — recorded demonstration »
   (le badge « REPRESENTATIVE » seul est corrigé en « recorded run ·
   demonstration », vocabulaire de l'audit §2.4).
5. **Chiffres datés** : 87 assets / 173 paths / 37 packages etc. —
   toujours « lab dataset, 2026-12-08 », jamais des métriques de production.

## M1 — CBOM Explorer (couche 78)

| | |
|---|---|
| **Fonction** | Parcourir un CBOM réel : actifs → algorithmes → classes d'exposition, avec les angles morts en première classe. |
| **Ancrage** | /en/platform (section M1) + lien depuis /en/pqc (« inside the algorithms ») |
| **Données** | `harch-tsf/examples/cbom__reference.json` (witness : 2 actifs, 2 relations, 2 angles morts) + dataset lab (87 actifs, 37 relations) exporté en JSON figé à la build |
| **UX** | 3 volets : (a) liste actifs mono (id, kind, location, famille algo) ; (b) fiche actif : algorithme brut → famille → classe NIST IR 8547, validation, provenance ; (c) relations sortantes avec états. Filtre par classe d'exposition (quantum-exposed / legacy-deprecated / quantum-safe / not-assessable). |
| **Panneau angles morts** | les `blind_spots` hérités affichés EN TÊTE (« ce que ce CBOM ne voit pas ») — la discipline 78 rendue visible. |
| **Interaction** | clic actif → fiche ; clic relation → mise en évidence de l'arête avec sa preuve/basis ; recherche par id. |
| **Preuve intégrité** | empreinte SHA-256 du JSON consommé affichée en méta mono (vérifiable). |
| **Motion** | transitions 300 ms ease-ui entre volets ; aucun effet décoratif. |
| **Priorité 84** | P1 (avec M2) — il porte le récit « comprendre l'exposition ». |

## M2 — Dependency Path Walker (couche 80)

| | |
|---|---|
| **Fonction** | Suivre la propagation d'un actif exposé : chemins multi-sauts explicites, chaque saut avec son état et sa base. |
| **Ancrage** | /en/platform (section M2) + /en/pqc/timeline (« qui dépend de quoi ») |
| **Données** | `migration__reference.json` — 173 paths, 69 constraints, 37 sources, propagation.blast_radius (dataset lab). |
| **UX** | Sélecteur d'actif source (mono) → rendu SVG : nœuds actifs, arêtes colorées par état (confirmed olive plein / potential taupe pointillé) ; path sélectionné → rail de droite : chaque hop listé (relation id, endpoints, état, proof/basis au dos) ; `depth` et `inferred_hops` affichés. Légende : « un chemin potential reste potential — jamais confirmé par accumulation » (mur 80 rendu lisible). |
| **Interaction** | clic nœud → expansion 1 saut ; clic path → rail ; toggle « hide inferred » (jamais supprimés, masqués). |
| **Motion** | dessin progressif des arêtes 420 ms au premier path (proof de « chemins explicites »). |
| **Priorité 84** | P1. |

## M3 — Governed Approval Flow (couche 81)

| | |
|---|---|
| **Fonction** | Montrer le passage proposed → approved comme décision humaine gouvernée, et le cas de dérive (approbation périmée). |
| **Ancrage** | /en/platform (section M3) — LE cas fondateur du 81. |
| **Données** | `orchestration__reference.json` — 37 packages, decision_log, scope_fingerprint. |
| **UX** | Frise d'états verticale : package → proposed (taupe) → [journal décision : auteur Vitalcheffe, date, motif, périmètre + empreinte] → approved (olive). Puis le scénario dérive : relation change → ancienne/nouvelle empreinte affichées → approved devient **stale** (sable, barré) → disponibilité retombe **bloqué** (error) → ré-approbation = nouveau passage humain. |
| **Mur rendu visible** | « le moteur ne règle jamais sa propre proposition » — l'auteur des décisions est humain, affiché. Aucun vocabulaire d'exécution (exécuté, deployé) n'apparaît. |
| **Interaction** | 3 pas narratifs (apprécié → dérive → ré-approbation), navigation par étapes ; chaque état cite le champ réel du JSON. |
| **Priorité 84** | P2 — préversion statique (états affichés) ; interactivité au 85. |

## M4 — Migration Sequencer (couche 81)

| | |
|---|---|
| **Fonction** | Montrer l'ordonnancement : 37 positions déterministes, 8 dépendances dures — UN ORDRE, PAS UN CALENDRIER (limite fondatrice du 81). |
| **Ancrage** | /en/platform (section M4) + /en/pqc/roadmap. |
| **Données** | `orchestration__reference.json` — program.schedule, preconditions (6). |
| **UX** | Rail horizontal scrollable de 37 cartes mono compactes (position, id package, priorité héritée) ; les 8 arêtes dures rendues par des connecteurs SVG au-dessus du rail ; survol → préconditions + blocking_reasons (15 packages bloqués, raisons citées) ; légende OBLIGATOIRE : « an order, never a calendar — no dates, no resources, no org constraints » (la limite fondatrice affichée). |
| **Interaction** | clic package → fiche latérale ; filtre ready/blocked. |
| **Priorité 84** | P2. |

## M5 — Free TLS Scan (couche publique, LIVE — le modèle)

| | |
|---|---|
| **Fonction** | Exécution réelle : verdict PQC d'un endpoint public en 30 s. |
| **État** | **DÉJÀ LIVE** (/pqc-scan + api/scan.py, murs 39/39 + 11/11 live) — il est le PREMIER module et le modèle : réel, défensif, borné. |
| **Décisions v25** | formulaire remonté dans le hero (audit §3.2.4) ; « Scan » = CTA acide primaire ; vocabulaire « recorded run · demonstration » pour les exemples pré-rendus. |
| **Priorité 84** | corrections UX uniquement (formulaire dans hero + hiérarchie CTA). |

## Implémentation 84 (règles techniques)

1. **Statique d'abord** : les modules M1–M4 consomment des JSON FIGÉS À LA
   BUILD (export des exemples harch-tsf dans `data/` du site, empreinte
   enregistrée) — zéro appel réseau, zéro simulation runtime.
2. Chaque module est un composant autonome (`data-module`), dégradé
   proprement sans JS (table data statique équivalente).
3. Les modules déclarent leur source dans `data-source` (id artefact +
   sha256) — vérifiable par audit.
4. M5 reste l'unique exécution live ; aucune nouvelle fonction serverless
   au 84.
5. Ordre de livraison 84 : corrections M5 → M1 → M2 → ancrage pages →
   M3/M4 statiques.
