#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vlm_85.py — WALL 2 (chantier 85) : analyses VLM structurées des états
interactifs. Chaque analyse vise une exigence 85 PRÉCISE (pas une grille
générique) : replay gouverné M3 (lisible sans expertise), fiche M4 (ordre
jamais calendrier), dataset M1 filtré (provenance visible), mobile M3
(garanties 1-3-5 sur viewport tactile). Réponses JSON strictes."""
import json
import os
import subprocess

SHOTS = "/home/z/my-project/ecosystem/harch-security/qa/chantier85/audit"
OUT = "/home/z/my-project/ecosystem/harch-security/qa/chantier85/vlm"
os.makedirs(OUT, exist_ok=True)


def vli(prompt, image, out):
    r = subprocess.run(["z-ai", "vision", "-p", prompt, "-i", image,
                        "-o", out], capture_output=True, text=True, timeout=300)
    try:
        return json.load(open(out))["choices"][0]["message"]["content"]
    except Exception:
        return "ERREUR: " + ((r.stderr or r.stdout or "aucune sortie")[:300])


def framed(tag, capture, prompt):
    outj = "%s/%s.json" % (OUT, tag)
    if os.path.exists(outj) and os.path.getsize(outj) > 200:
        txt = json.load(open(outj))["choices"][0]["message"]["content"]
    else:
        txt = vli(prompt, "%s/%s.png" % (SHOTS, capture), outj)
    open("%s/%s.md" % (OUT, tag), "w").write(txt)
    return txt


COMMON = (" Tu es auditeur UX senior. Réponds STRICTEMENT en JSON "
          "{'verdict':'pass'|'fail','defauts':[{'id':..,'gravite':'bloquant'|"
          "'mineur','quoi':..,'ou':..}],'points_forts':[..]}. Sans commentaire "
          "hors JSON.")

Q = {}

# 1 — M3 étape dérive (desktop) : le cœur du 85
Q["m3_drift"] = (
 "Capture 1920x1040 d'un module web « Governed Approval Flow » (Harch Security) "
 "montrant L'ÉTAPE 4 d'un replay interactif en 6 étapes : une approbation devenue "
 "périmée (dérive de périmètre). Exigences : (a) un état clairement affiché : "
 "gouvernance « approved », validité « stale » (barrée/sable), disponibilité "
 "« blocked » (rouge) — trois badges distincts et lisibles ; (b) une empreinte de "
 "périmètre monospace visible (c561c41d…) et un périmètre de 13 actifs où les "
 "actifs ENTRÉS EN DÉRIVE se distinguent des deux actifs d'origine ; (c) un "
 "journal de décision visible avec au moins 3 entrées dont une « scope-drift » "
 "signée par le moteur et une « decision-settled » signée par un humain "
 "(Vitalcheffe) ; (d) une navigation d'étapes (précédente/suivante/6 points/"
 "reset) visible et cohérente ; (e) le tout compréhensible par un lecteur NON "
 "cryptographe (la légende explique la dérive en langage clair)." + COMMON)

# 2 — M4 fiche + filtre bloqués (desktop)
Q["m4_sheet"] = (
 "Capture 1920x1040 du module « Migration Sequencer » (Harch Security) : un rail "
 "horizontal de packages dont certains sont filtrés « bloqués » (15 sur 37), et "
 "une FICHE de package affichée sous le rail. Exigences : (a) la fiche cite le "
 "package, sa position, sa disponibilité, ses raisons de blocage AVEC leurs "
 "bases, ses facteurs de priorité, son périmètre et son empreinte ; (b) les "
 "filtres (all/bloqués/en attente) sont visibles avec compteurs ; (c) AUCUNE date "
 "de calendrier n'apparaît (c'est un ordre, jamais un calendrier) ; (d) la "
 "hiérarchie typographique est claire (fiche lisible, rail compact)." + COMMON)

# 3 — M1 dataset filtré (desktop)
Q["m1_filtered"] = (
 "Capture 1920x1040 du module « CBOM Explorer » (Harch Security) : un explorateur "
 "de dataset de laboratoire avec 87 actifs cryptographiques filtrés. Exigences : "
 "(a) des chips de filtre par classe d'exposition (quantum-exposed, quantum-safe, "
 "legacy-deprecated, not-assessable, unclassified) avec compteurs, dont une "
 "active ; (b) un champ de recherche rempli (« rsa ») ; (c) un compteur de "
 "lignes mis à jour (sous-ensemble de 28) ; (d) une table dont chaque ligne porte "
 "id, nature, algorithme/famille, classe et BASE (pourquoi cette classe) ; "
 "(e) une méta de provenance (assessment + sha256) visible ; (f) aucune donnée "
 "ne déborde de son conteneur." + COMMON)

# 4 — M3 dérive sur mobile (garantie 5)
Q["m3_mobile"] = (
 "Capture 375x812 (mobile) du CONTENU de l'étape 4 (dérive) du module « Governed "
 "Approval Flow » (Harch Security) — la navigation d'étapes est juste au-dessus. "
 "Exigences mobiles : (a) les boutons de "
 "navigation d'étapes (précédente/suivante/reset) et les 6 points sont tapables "
 "(hauteurs généreuses, pas de chevauchement) ; (b) les badges d'état restent "
 "lisibles sur petit écran ; (c) le périmètre (chips d'actifs) s'enroule sans "
 "débordement horizontal ; (d) le journal de décision reste lisible ; (e) aucun "
 "élément n'est coupé ou superposé par une barre fixe." + COMMON)


# 5 — M3 navigation mobile (garantie 5 : tap targets)
Q["m3_mobile_nav"] = (
 "Capture 375x812 (mobile) de la barre de navigation d'étapes d'un module "
 "interactif « Governed Approval Flow » (Harch Security) : boutons précédente / "
 "suivante / reset, six pastilles numérotées (une active), compteur « stage 4/6 ». "
 "Exigences : (a) chaque bouton et pastille est tapable — hauteur ≥ 44 px, "
 "aucun chevauchement entre contrôles ; (b) l'état désactivé de « previous » "
 "(étape 4 atteinte par saut direct) reste lisible et non ambigu ; (c) la pastille "
 "active (4) se distingue nettement des inactives ; (d) la ligne est alignée et "
 "densité lisible ; (e) aucune coupure par une barre fixe sur CETTE vue." + COMMON)

VERDICTS = {}
for tag, (capture, prompt) in {
        "m3_drift": ("05-m3-drift", Q["m3_drift"]),
        "m4_sheet": ("07-m4-sheet-blocked", Q["m4_sheet"]),
        "m1_filtered": ("02-m1-filtered", Q["m1_filtered"]),
        "m3_mobile": ("m1-m3-stage", Q["m3_mobile"]),
        "m3_mobile_nav": ("m1-m3-nav", Q["m3_mobile_nav"]),
}.items():
    print("== VLM", tag)
    txt = framed(tag, capture, prompt)
    print(txt[:600])
    print()
    try:
        v = json.loads(txt[txt.find("{"):txt.rfind("}") + 1])
        VERDICTS[tag] = v
    except Exception:
        VERDICTS[tag] = {"parse": "KO", "raw": txt[:400]}

ok = 0
for t, v in VERDICTS.items():
    if isinstance(v, dict) and v.get("verdict") == "pass":
        ok += 1
with open(os.path.join(OUT, "SYNTHESE.json"), "w") as f:
    json.dump(VERDICTS, f, indent=1, ensure_ascii=False)
print("verdicts pass: %d/%d → %s" % (ok, len(VERDICTS), OUT + "/SYNTHESE.json"))
