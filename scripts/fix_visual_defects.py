#!/usr/bin/env python3
"""Wave-1 stabilization fixes:
V1 distinct closing sections (20 pages, EN+FR) — replaces verbatim hero duplication
V2 footer legal notes: 'skeleton' → 'in preparation'
V3 legal page container alignment + distinct closing
V4 header utility-bar preview truncation (mobile)
V5 StatBand 5-column layout
V6 dark-section contrast bumps (neutral-400 → neutral-300)
"""
import json, re

# ---------------------------------------------------------------- V1: closings
CLOSINGS = {
  # catalog file -> (json path, EN copy, FR copy)
  "company.json": ("company.closing",
    ("About", "Development stage, stated plainly",
     "HarchCorp is the parent company. Harch Security is its cybersecurity company — engineered in Morocco, international by ambition, and described here exactly as it exists today."),
    ("À propos", "Phase de développement, énoncée simplement",
     "HarchCorp est la société mère. Harch Security est sa société de cybersécurité — conçue au Maroc, internationale par ambition, et décrite ici exactement telle qu'elle existe aujourd'hui.")),
  "audiences.json": ("audiences.index.closing",
    ("Audiences", "Every door leads to the same honest platform",
     "Whatever your role, the destination is identical: an engineering-stage platform where every claim maps to something implemented or explicitly planned."),
    ("Profils", "Chaque porte mène à la même plateforme honnête",
     "Quel que soit votre rôle, la destination est identique : une plateforme en phase d'ingénierie où chaque affirmation correspond à quelque chose d'implémenté ou d'explicitement planifié.")),
  "capabilities.json:assessments": ("capabilities.assessments.closing",
    ("Security assessments", "Assessment as engineering, not theater",
     "The workflow is implemented and tested on synthetic data; the commercial service will open once the founder confirms the first engagement model."),
    ("Évaluations de sécurité", "L'évaluation comme ingénierie, pas comme théâtre",
     "Le flux de travail est implémenté et testé sur données synthétiques ; le service commercial ouvrira lorsque le fondateur aura confirmé le premier modèle d'engagement.")),
  "capabilities.json:vulnerability": ("capabilities.vulnerability.closing",
    ("Vulnerability management", "From finding to verified remediation",
     "Detection, validation and reporting run end to end — the status labels show exactly what exists today."),
    ("Gestion des vulnérabilités", "Du constat à la remédiation vérifiée",
     "Détection, validation et rapportage fonctionnent de bout en bout — les badges d'état montrent exactement ce qui existe aujourd'hui.")),
  "industries.json": ("industries.index.closing",
    ("Industries", "Sector pages arrive with the services",
     "Industry framing exists today; per-sector pages follow in a later wave — no invented clients, no fabricated references."),
    ("Secteurs", "Les pages sectorielles arriveront avec les services",
     "Le cadrage sectoriel existe aujourd'hui ; les pages par secteur suivront dans une vague ultérieure — aucun client inventé, aucune référence fabriquée.")),
  "knowledge.json:index": ("knowledge.index.closing",
    ("Insights", "The library opens with indexes; substance follows",
     "Concept explainers and glossary entries arrive in later waves — every published page will carry real content, never placeholders."),
    ("Connaissances", "La bibliothèque s'ouvre sur des index ; la substance suivra",
     "Les expliqués de concepts et les entrées de glossaire arrivent dans les vagues suivantes — chaque page publiée portera du contenu réel, jamais des placeholders.")),
  "knowledge.json:concepts": ("knowledge.concepts.closing",
    ("Concepts", "One concept per page, each substantive",
     "The index is live; concept explainers land in a later wave — no thin pages will be published to fill the map."),
    ("Concepts", "Un concept par page, chacun substantiel",
     "L'index est en ligne ; les expliqués de concepts arriveront dans une vague ultérieure — aucune page creuse ne sera publiée pour remplir la carte.")),
  "platform.json:workforce": ("platform.workforce.closing",
    ("AI workforce", "An operational workforce, not agent theater",
     "Roles, permissions and separation of duties are enforced in code — the same discipline a human team would carry."),
    ("Effectif IA", "Un effectif opérationnel, pas du théâtre d'agents",
     "Rôles, permissions et séparation des tâches sont imposés dans le code — la même discipline qu'une équipe humaine.")),
  "platform.json:architecture": ("platform.architecture.closing",
    ("Architecture", "A modular monolith with deliberate boundaries",
     "Gateway, services and persistence are separated and tested — every subsystem isolated and documented."),
    ("Architecture", "Un monolithe modulaire aux frontières délibérées",
     "Passerelle, services et persistance sont séparés et testés — chaque sous-système isolé et documenté.")),
  "platform.json:evidence": ("platform.evidence.closing",
    ("Evidence engine", "Every finding carries hash-verified proof",
     "Evidence records are hashed, traceable and validated by humans — the trust backbone of the platform."),
    ("Moteur de preuves", "Chaque constat s'appuie sur des preuves vérifiées par empreinte",
     "Les enregistrements de preuve sont hachés, traçables et validés par des humains — la colonne vertébrale de confiance de la plateforme.")),
  "platform.json:gateway": ("platform.gateway.closing",
    ("Model gateway", "Governed model access, visible in code",
     "Budgets, policies and usage accounting are enforced per call; the GLM connector stays disabled until contractual clearance."),
    ("Passerelle de modèles", "Un accès aux modèles gouverné, visible dans le code",
     "Budgets, politiques et comptabilité d'usage sont imposés à chaque appel ; le connecteur GLM reste désactivé jusqu'à l'autorisation contractuelle.")),
  "platform.json:reporting": ("platform.reporting.closing",
    ("Reporting", "Drafts become finalized, attributable reports",
     "Finalization is refused while findings remain unvalidated — the report you read is the report that was verified."),
    ("Rapports", "Les brouillons deviennent des rapports finalisés et attribuables",
     "La finalisation est refusée tant que des constats restent non validés — le rapport que vous lisez est le rapport qui a été vérifié.")),
  "platform.json:operationalInfrastructure": ("platform.operationalInfrastructure.closing",
    ("Security architecture", "The platform's own defenses, stated plainly",
     "RBAC, tenant isolation, scrypt sessions and an append-only audit trail — implemented, not aspirational."),
    ("Architecture de sécurité", "Les défenses propres de la plateforme, énoncées simplement",
     "RBAC, isolation des clients, sessions scrypt et piste d'audit en ajout seul — implémenté, pas aspirationnel.")),
  "platform.json:missionManagement": ("platform.missionManagement.closing",
    ("Task lifecycle", "A state machine that refuses illegal moves",
     "Transitions are audited and rejected when invalid — operational discipline encoded in the platform."),
    ("Cycle de vie des tâches", "Une machine à états qui refuse les mouvements illégaux",
     "Les transitions sont auditées et rejetées quand elles sont invalides — une discipline opérationnelle encodée dans la plateforme.")),
  "platform.json:validation": ("platform.validation.closing",
    ("Validation", "Humans validate every determination",
     "Separation of duties is structural: the executor cannot validate their own findings."),
    ("Validation", "Des humains valident chaque détermination",
     "La séparation des tâches est structurelle : l'exécutant ne peut pas valider ses propres constats.")),
  "trust.json:index": ("trust.index.closing",
    ("Trust", "Trust is engineered, not claimed",
     "Authorization, evidence, validation and governance are enforced in code — everything else follows the same discipline."),
    ("Confiance", "La confiance s'ingénie, elle ne se décrète pas",
     "Autorisation, preuves, validation et gouvernance sont imposées dans le code — tout le reste suit la même discipline.")),
  "trust.json:authorization": ("trust.authorization.closing",
    ("Authorization", "No mission without written authorization",
     "Scope is bounded and recorded before any execution — non-negotiable."),
    ("Autorisation", "Pas de mission sans autorisation écrite",
     "Le périmètre est borné et enregistré avant toute exécution — non négociable.")),
  "trust.json:dataProtection": ("trust.dataProtection.closing",
    ("Data protection", "Synthetic data only, by policy",
     "During development the platform touches no real client data; tenant isolation is enforced for the day it does."),
    ("Protection des données", "Données synthétiques uniquement, par politique",
     "Pendant le développement, la plateforme ne touche aucune donnée client réelle ; l'isolation des clients est imposée pour le jour où elle le fera.")),
  "trust.json:governance": ("trust.governance.closing",
    ("Governance", "Decision rights, pause-safe operations",
     "The founder holds the authorization boundaries; operations pause safely when rules are unsettled."),
    ("Gouvernance", "Droits de décision, opérations pausables",
     "Le fondateur détient les frontières d'autorisation ; les opérations se mettent en pause en sécurité quand les règles ne sont pas fixées.")),
  "trust.json:humanOversight": ("trust.humanOversight.closing",
    ("Human oversight", "Accountability stays with humans",
     "Every determination passes a human gate before it becomes a finding."),
    ("Supervision humaine", "La responsabilité reste humaine",
     "Chaque détermination franchit une porte humaine avant de devenir un constat.")),
}

# pages whose closing DarkSection must be rewritten  (file -> t prefix)
PAGES = {
  "about": "",
  "audiences": "index.",
  "capabilities/security-assessments": "",
  "capabilities/vulnerability-management": "",
  "industries": "index.",
  "insights": "",
  "insights/concepts": "",
  "platform/ai-workforce": "",
  "platform/architecture": "",
  "platform/evidence-engine": "",
  "platform/model-gateway": "",
  "platform/reporting": "",
  "platform/security-architecture": "",
  "platform/task-lifecycle": "",
  "platform/validation": "",
  "trust": "",
  "trust/authorization": "",
  "trust/data-protection": "",
  "trust/governance": "",
  "trust/human-oversight": "",
}

BASE = "src/app/(site)/[locale]"

def set_path(obj, dotted, value):
    parts = dotted.split(".")
    node = obj
    for p in parts[:-1]:
        node = node.setdefault(p, {})
    node[parts[-1]] = value

def get_path(obj, dotted):
    node = obj
    for p in dotted.split("."):
        node = node[p]
    return node

# 1) rewrite closing DarkSection blocks in pages
for page, prefix in PAGES.items():
    path = f"{BASE}/{page}/page.tsx"
    src = open(path).read()
    p = prefix  # "" or "index."
    # match both one-line and wrapped lede forms
    pat = re.compile(
        r'<DarkSection label=\{t\("' + re.escape(p) + r'hero\.label"\)\}'
        r' title=\{t\("(?:' + re.escape(p) + r'hero(?:\.secondary\.label|\.title)?)"\)\}>\s*'
        r'<p className="max-w-\[720px\] text-body leading-relaxed text-neutral-400">\s*'
        r'\{t\("' + re.escape(p) + r'hero\.lede"\)\}\s*</p>\s*'
        r'</DarkSection>'
    )
    repl = (
        '<DarkSection label={t("closing.label")} title={t("closing.title")}>\n'
        '        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">{t("closing.lede")}</p>\n'
        '      </DarkSection>'
    )
    src2, n = pat.subn(repl, src, count=1)
    assert n == 1, f"no closing block matched in {path}"
    open(path, "w").write(src2)
print("pages rewritten:", len(PAGES))

# 2) add closing copy to catalogs
for key, (jpath, en, fr) in CLOSINGS.items():
    cat = key.split(":")[0]
    for lang, copy in (("en", en), ("fr", fr)):
        p = f"src/messages/{lang}/{cat}"
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        set_path(data, jpath, {"label": copy[0], "title": copy[1], "lede": copy[2]})
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
print("catalog closings added:", len(CLOSINGS) * 2)

# 3) legal shared closing + footer notes
for lang, note, prep in (("en", "skeleton", "in preparation"), ("fr", "squelette", "en préparation")):
    p = f"src/messages/{lang}/legal.json"
    data = json.load(open(p, encoding="utf-8"))
    sh = data["shared"]
    if lang == "en":
        sh["closingTitle"] = "Legal texts in preparation — structure first"
        sh["closingLede"] = "These notices state structure and intent today; binding language arrives after legal verification, before any commercial launch."
    else:
        sh["closingTitle"] = "Textes légaux en préparation — la structure d'abord"
        sh["closingLede"] = "Ces avis énoncent aujourd'hui la structure et l'intention ; le langage contraignant arrivera après vérification juridique, avant tout lancement commercial."
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    p = f"src/messages/{lang}/common.json"
    data = json.load(open(p, encoding="utf-8"))
    for g in data["footer"]["groups"]:
        for l in g["links"]:
            if l.get("note") == note:
                if "cookies" in l["href"]:
                    l.pop("note")  # cookies page is published (minimal, honest)
                else:
                    l["note"] = prep
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("legal closing + footer notes done")

# 4) legal page: align containers + distinct closing
p = "src/components/site/legal-page.tsx"
src = open(p).read()
src = src.replace(
    '''      {/* Pending-verification banner */}
      <div className="bg-white">
        <div className="mx-auto max-w-editorial px-6 pb-12 md:px-12">''',
    '''      {/* Pending-verification banner — aligned to the hero container gutter */}
      <div className="bg-white pt-16">
        <div className="mx-auto max-w-wide px-6 pb-12 md:px-12 xl:px-24">
          <div className="max-w-editorial">''')
src = src.replace(
    '''      {/* Sections — editorial measure */}
      <div className="bg-white pb-8">
        <div className="mx-auto max-w-editorial px-6 md:px-12">''',
    '''      {/* Sections — editorial measure inside the site container */}
      <div className="bg-white pb-8">
        <div className="mx-auto max-w-wide px-6 md:px-12 xl:px-24">
          <div className="max-w-editorial">''')
# close the extra wrapper divs (two added <div className="max-w-editorial">)
src = src.replace('''          </div>
        </div>
      </div>

      {/* Sections''', '''          </div>
        </div>
      </div>

      {/* Sections''')  # banner already balanced above
src = src.replace('''      <DarkSection label={legalLabel} title={t("title")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-400">
          {tShared("pendingTitle")}
        </p>
      </DarkSection>''',
'''      <DarkSection label={legalLabel} title={tShared("closingTitle")}>
        <p className="max-w-[720px] text-body leading-relaxed text-neutral-300">
          {tShared("closingLede")}
        </p>
      </DarkSection>''')
open(p, "w").write(src)
print("legal page rewritten")

# 5) StatBand: support 5-item rows
p = "src/components/site/brand-v3.tsx"
src = open(p).read()
src = src.replace(
    '''      className={`grid grid-cols-2 gap-6 border-t pt-8 md:grid-cols-4 xl:gap-8 ${
        dark ? "border-neutral-800" : "border-neutral-200"
      }`}''',
    '''      className={`grid grid-cols-2 gap-6 border-t pt-8 xl:gap-8 ${
        items.length > 4 ? "md:grid-cols-5" : "md:grid-cols-4"
      } ${dark ? "border-neutral-800" : "border-neutral-200"}`}''')
open(p, "w").write(src)

# 6) PageHero lede contrast + EditorialRows dark body contrast
p = "src/components/site/page-kit.tsx"
src = open(p).read()
src = src.replace(
    '<p className="mt-8 max-w-lede text-body-lg leading-relaxed text-neutral-400 md:text-lede">',
    '<p className="mt-8 max-w-lede text-body-lg leading-relaxed text-neutral-300 md:text-lede">')
src = src.replace(
    '''            className={`text-caption xl:text-body leading-relaxed ${
              dark ? "text-neutral-400" : "text-neutral-600"
            }`}''',
    '''            className={`text-caption xl:text-body leading-relaxed ${
              dark ? "text-neutral-300" : "text-neutral-600"
            }`}''')
open(p, "w").write(src)

# 7) header utility bar preview truncation
p = "src/components/site/header.tsx"
src = open(p).read()
src = src.replace(
    '''        <div className="mx-auto flex h-9 max-w-wide items-center justify-between px-6 md:px-12 xl:px-24">
          <p className="font-mono text-label uppercase tracking-widest text-neutral-400">''',
    '''        <div className="mx-auto flex h-9 max-w-wide items-center justify-between gap-4 px-6 md:px-12 xl:px-24">
          <p className="min-w-0 truncate font-mono text-label uppercase tracking-widest text-neutral-400">''')
open(p, "w").write(src)
print("component fixes done")
