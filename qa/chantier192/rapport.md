# Chantier 192 — /attack : le case file à onglets sous la kill chain

29 déc. 2026 · suite du 191. Le scan r129 montre que la section « See what one
flaw can reach » de la référence porte un cluster à ONGLETS (Solution /
Reproduction / Network requests / Analysis — les tabs relevés dans le profile
DOM) que notre page n'avait pas : la chaîne était racontée, le case file absent.

## Ce qui a été fait

- **Le finding que la chaîne a déposé** : FindingDetail (le kit 129 — dial
  CVSS, delta ledger, quatre vrais onglets) monté en cluster deux colonnes
  sous l'AttackPath — gauche le texte, droite le case file. La grammaire de
  la référence, la pièce du kit, zéro nouveau composant.
- La méta ligne gauche raccourcie (« proof attached · retest live ») —
  l'orpheline « on » notée par la VLM ne peut plus se produire.

## QA (et la leçon de capture)

- tsc 0 · build 56/56 · /attack 1440/390 : 0 erreur console, 0 px de
  débordement
- La première lecture VLM disait le panel absent et le texte à opacité ~0,1 :
  réfuté au DOM (5 éléments tab présents, opacités 0,98/0,94 — la capture
  avait photographié la transition de reveal en cours). Re-capture avec
  1,6 s de settle : opacités 1/1, PANEL « fully rendered (dial 8.2, header,
  chips, tabs) », DEFECTS none.
- Réflexe conservé : mesurer avant de changer — le DOM prime sur la capture,
  la capture prime sur l'impression.

## Dette

Aucune. /attack est maintenant au niveau des quatre pages 189 et des six
pages 190 — la famille /products complète et sa porte d'entrée.
