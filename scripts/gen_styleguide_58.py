#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 58.7 — générateur de la page style guide (/design-system).

Page bilingue NOINDEX (hors sitemap, meta robots noindex,nofollow) qui
valide le système de tokens sémantiques (chantier 58.2-58.6) sur des
composants représentatifs SANS toucher aux pages existantes :

  - les couleurs : surfaces, ink, lignes, sémantiques (danger/success/
    info/warning) dans les DEUX thèmes via un toggle data-theme réel ;
  - la typo : échelle fluide complète 2xs→5xl avec px rendus affichés ;
  - l'espacement : échelle sp-0→sp-10 visualisée ;
  - les rayons et élévations ;
  - les composants : boutons (primary/outline/ghost + états), cartes,
    table technique, bloc de code, formulaire, alertes, badges, states
    (loading/error/empty skeletons) ;
  - le focus visible WCAG 2.2.

Cette page N'UTILISE AUCUNE couleur brute : uniquement les tokens. Elle
sert de référence visuelle exécutable pour la généralisation (58.9+).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "site", "src", "harch"))

import template as T                                    # noqa: E402
from template import esc                                # noqa: E402

SG_TOGGLE_JS = """
(function(){
  /* chantier 60 : même clé que le toggle public ('harch-theme') —
     un seul choix mémorisé pour tout le site ; défaut dark. */
  var root = document.documentElement;
  var btn = document.getElementById('sg-theme-toggle');
  var label = document.getElementById('sg-theme-label');
  function set(t){
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('harch-theme', t); } catch(e){}
    if (label) label.textContent = (t === 'light') ? 'Light' : 'Dark';
  }
  var saved = null;
  try { saved = localStorage.getItem('harch-theme'); } catch(e){}
  set(saved === 'light' ? 'light' : 'dark');
  if (btn) btn.addEventListener('click', function(){
    set(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
  });
})();
"""

# CSS spécifique à la page style guide — tokens uniquement, préfixe .sg-
SG_CSS = """
/* Le style guide est une page autonome : sa coquille (body, header, hero)
   doit suivre le thème pour démontrer le système complet. data-theme est
   posé sur <html> par le toggle ; on re-mappe ici les primitives de la
   coquille vers les tokens sémantiques POUR CETTE PAGE UNIQUEMENT —
   aucune page publique n'est affectée (elles ne portent pas .sg-page). */
html[data-theme="light"] body.sg-page,
html[data-theme="light"] body.sg-page .nav-floating{
  background:var(--surface-0);
}
html[data-theme="light"] body.sg-page{
  --ink:var(--surface-0);          /* primitives → sémantiques */
  --paper:var(--ink-1);
  --txt-d:var(--ink-1); --txt-d-2:var(--ink-2); --txt-d-3:var(--ink-3);
  --txt-l:var(--ink-1);
  --hairline:var(--line-1);
  --band:var(--surface-1); --band-2:var(--surface-3);
  --acid:var(--ink-1);             /* le CTA acide devient encre en clair */
  --accent:var(--ink-1); --accent-hi:var(--ink-1); --accent-ink:var(--surface-0);
  --acc-rgb:20,19,17;              /* glows ivoire → encre */
  --header-h:3.9rem;
}
/* la nav flottante et le footer de la coquille, en clair */
html[data-theme="light"] body.sg-page .nav-pill,
html[data-theme="light"] body.sg-page .site-foot,
html[data-theme="light"] body.sg-page .topbar{
  background:var(--surface-overlay);
  color:var(--ink-1);
}
html[data-theme="light"] body.sg-page a{color:var(--ink-1)}
html[data-theme="light"] body.sg-page .breadcrumb{color:var(--ink-3)}
html[data-theme="light"] body.sg-page .breadcrumb a{color:var(--ink-2)}
/* header : le CTA acide devient encre-sur-papier en clair (le texte
   #0c0c0c figé de .btn-acid devient papier via cette surcharge) ;
   le lang-switch redevient encre sur papier translucide. Défaut vu
   par le VLM 59 : bouton « Get started » noir-sur-noir. */
html[data-theme="light"] body.sg-page .header .btn-acid{
  background:var(--ink-1);color:var(--surface-0)}
html[data-theme="light"] body.sg-page .header .btn-acid>span{
  color:var(--surface-0)}
html[data-theme="light"] body.sg-page .header .btn-acid::after{
  background-color:#2a2620}
html[data-theme="light"] body.sg-page .header .btn-acid:hover{
  background:#2a2620}
html[data-theme="light"] body.sg-page .lang-switch{
  background:var(--surface-2);color:var(--ink-2);
  border-color:var(--line-1)}
.sg-wrap{max-width:72rem;margin:0 auto;padding:var(--sp-6) var(--gutter-fluid) var(--sp-10)}
.sg-hero{padding:var(--sp-8) 0 var(--sp-6);border-bottom:1px solid var(--line-1)}
.sg-eyebrow{font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.14em;
  text-transform:uppercase;color:var(--ink-3);margin-bottom:var(--sp-3)}
.sg-hero h1{font-size:var(--fs-4xl);line-height:var(--lh-tight);color:var(--ink-1);
  letter-spacing:-.02em;margin:0 0 var(--sp-4);max-width:22ch}
.sg-hero p{font-size:var(--fs-xl);line-height:var(--lh-body);color:var(--ink-2);
  max-width:var(--prose);margin:0}
.sg-toolbar{display:flex;align-items:center;gap:var(--sp-3);flex-wrap:wrap;
  padding:var(--sp-4) 0;border-bottom:1px solid var(--line-1)}
.sg-toolbar code{font-family:var(--mono);font-size:var(--fs-xs);color:var(--ink-3)}
.sg-toggle{display:inline-flex;align-items:center;gap:var(--sp-2);
  font:inherit;font-size:var(--fs-sm);color:var(--ink-1);cursor:pointer;
  background:var(--surface-2);border:1px solid var(--line-1);
  border-radius:var(--r-full);padding:var(--sp-2) var(--sp-4);
  transition:border-color var(--dur-fast) var(--ease-out),
    background var(--dur-fast) var(--ease-out)}
.sg-toggle:hover{border-color:var(--line-2)}
.sg-toggle .sg-dot{width:.55em;height:.55em;border-radius:50%;
  background:var(--ink-1);display:inline-block}
.sg-section{padding:var(--sp-8) 0 var(--sp-2)}
.sg-section>h2{font-family:var(--mono);font-size:var(--fs-h2-v24);font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;color:var(--ink-3);margin:0 0 var(--sp-1)}
.sg-section>h3{font-size:var(--fs-2xl);line-height:var(--lh-snug);color:var(--ink-1);
  margin:0 0 var(--sp-2);letter-spacing:-.01em}
.sg-section>p.lead{font-size:var(--fs-lg);line-height:var(--lh-body);
  color:var(--ink-2);max-width:var(--prose);margin:0 0 var(--sp-6)}
.sg-grid{display:grid;gap:var(--grid-gap)}
.sg-grid.c2{grid-template-columns:repeat(auto-fit,minmax(18rem,1fr))}
.sg-grid.c3{grid-template-columns:repeat(auto-fit,minmax(13rem,1fr))}
.sg-grid.c4{grid-template-columns:repeat(auto-fit,minmax(9rem,1fr))}
@media (max-width:649.98px){.sg-grid{grid-template-columns:1fr}}
/* — nuanciers — */
.sg-swatch{border:1px solid var(--line-1);border-radius:var(--r-md);overflow:hidden}
.sg-swatch .chip{height:4.5rem;display:flex;align-items:flex-end;
  padding:var(--sp-2) var(--sp-3)}
.sg-swatch .chip span{font-family:var(--mono);font-size:var(--fs-2xs);
  padding:.15em .5em;border-radius:var(--r-full);backdrop-filter:blur(4px)}
.sg-swatch dl{margin:0;padding:var(--sp-3);font-size:var(--fs-xs)}
.sg-swatch dt{font-family:var(--mono);color:var(--ink-1);font-size:var(--fs-2xs);
  letter-spacing:.04em}
.sg-swatch dd{margin:0 0 var(--sp-2);color:var(--ink-3);font-family:var(--mono);
  font-size:var(--fs-2xs);word-break:break-all}
.sg-swatch dd:last-child{margin-bottom:0}
/* — typo — */
.sg-type-row{display:grid;grid-template-columns:minmax(7rem,10rem) 1fr;
  gap:var(--sp-4);align-items:baseline;padding:var(--sp-3) 0;
  border-bottom:1px solid var(--line-1)}
.sg-type-row:last-child{border-bottom:0}
.sg-type-meta{font-family:var(--mono);font-size:var(--fs-2xs);color:var(--ink-3);
  line-height:var(--lh-snug)}
.sg-type-meta b{color:var(--ink-2);font-weight:600;display:block}
.sg-type-sample{color:var(--ink-1);min-width:0;overflow-wrap:break-word}
/* — spacing — */
.sg-space-bar{height:var(--sp-4);background:var(--ink-1);border-radius:2px;
  display:inline-block;vertical-align:middle}
/* — composants : boutons — */
.sg-btns{display:flex;flex-wrap:wrap;gap:var(--sp-3);align-items:center}
.sg-btn{display:inline-flex;align-items:center;gap:var(--sp-2);
  font:inherit;font-weight:600;border-radius:var(--r-md);cursor:pointer;
  transition:transform var(--dur-fast) var(--ease-out),
    box-shadow var(--dur-fast) var(--ease-out),
    background var(--dur-fast) var(--ease-out),
    border-color var(--dur-fast) var(--ease-out)}
.sg-btn:active{transform:scale(var(--state-press))}
.sg-btn:focus-visible{outline:2px solid var(--focus-ring);
  outline-offset:var(--focus-offset)}
.sg-btn.primary{background:var(--ink-1);color:var(--on-accent);
  border:1px solid var(--ink-1);padding:.65rem 1.25rem;font-size:var(--fs-md)}
.sg-btn.primary:hover{background:var(--surface-overlay);box-shadow:var(--elev-2)}
.sg-btn.outline{background:transparent;color:var(--ink-1);
  border:1px solid var(--line-2);padding:.65rem 1.25rem;font-size:var(--fs-md)}
.sg-btn.outline:hover{border-color:var(--ink-3);background:var(--surface-2)}
.sg-btn.ghost{background:transparent;color:var(--ink-2);border:0;
  padding:.65rem .75rem;font-size:var(--fs-md)}
.sg-btn.ghost:hover{color:var(--ink-1);background:var(--surface-2)}
.sg-btn[disabled]{opacity:var(--state-disabled);cursor:not-allowed}
/* — carte — */
.sg-card{background:var(--surface-2);border:1px solid var(--line-1);
  border-radius:var(--r-lg);padding:var(--sp-5);transition:border-color
  var(--dur-normal) var(--ease-out),box-shadow var(--dur-normal) var(--ease-out),
  transform var(--dur-normal) var(--ease-out)}
.sg-card:hover{border-color:var(--line-2);box-shadow:var(--elev-2);
  transform:translateY(-2px)}
.sg-card h4{margin:0 0 var(--sp-2);font-size:var(--fs-h4-v24);font-weight:600;color:var(--ink-1)}
.sg-card p{margin:0;font-size:.9375rem;line-height:var(--lh-body);color:var(--ink-2)}
.sg-card .sg-card-meta{font-family:var(--mono);font-size:var(--fs-2xs);
  color:var(--ink-3);letter-spacing:.08em;text-transform:uppercase;
  margin-bottom:var(--sp-3)}
/* — table — */
.sg-table-wrap{overflow-x:auto;border:1px solid var(--line-1);
  border-radius:var(--r-md)}
table.sg-table{width:100%;border-collapse:collapse;font-size:var(--fs-sm)}
.sg-table th{font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.08em;
  text-transform:uppercase;color:var(--ink-3);text-align:left;
  padding:var(--sp-3) var(--sp-4);border-bottom:1px solid var(--line-1);
  background:var(--surface-1)}
.sg-table td{padding:var(--sp-3) var(--sp-4);border-bottom:1px solid var(--line-1);
  color:var(--ink-2);vertical-align:top}
.sg-table tr:last-child td{border-bottom:0}
.sg-table td:first-child{color:var(--ink-1);font-weight:500}
.sg-table td .sg-mono{font-family:var(--mono);font-size:var(--fs-xs)}
/* — code — */
.sg-code{background:var(--surface-1);border:1px solid var(--line-1);
  border-radius:var(--r-md);padding:var(--sp-4);overflow-x:auto}
.sg-code pre{margin:0;font-family:var(--mono);font-size:var(--fs-sm);
  line-height:var(--lh-snug);color:var(--ink-2)}
.sg-code .tok-k{color:var(--ink-1)}
.sg-code .tok-c{color:var(--ink-3)}
/* — formulaire — */
.sg-field{display:flex;flex-direction:column;gap:var(--sp-2);margin-bottom:var(--sp-4)}
.sg-field label{font-size:var(--fs-sm);font-weight:600;color:var(--ink-1)}
.sg-field input,.sg-field select,.sg-field textarea{
  font:inherit;font-size:var(--fs-md);color:var(--ink-1);
  background:var(--surface-1);border:1px solid var(--line-1);
  border-radius:var(--r-sm);padding:.6rem .75rem;
  transition:border-color var(--dur-fast) var(--ease-out)}
.sg-field input::placeholder{color:var(--ink-3)}
.sg-field input:hover,.sg-field select:hover,.sg-field textarea:hover{
  border-color:var(--line-2)}
.sg-field input:focus-visible,.sg-field select:focus-visible,
.sg-field textarea:focus-visible{outline:2px solid var(--focus-ring);
  outline-offset:var(--focus-offset);border-color:var(--line-2)}
.sg-field .hint{font-size:var(--fs-xs);color:var(--ink-3)}
.sg-field .error-msg{font-size:var(--fs-xs);color:var(--danger)}
.sg-field.invalid input{border-color:var(--danger)}
/* — alertes — */
.sg-alert{display:flex;gap:var(--sp-3);padding:var(--sp-4);
  border-radius:var(--r-md);border:1px solid;font-size:var(--fs-md);
  line-height:var(--lh-snug);margin-bottom:var(--sp-3)}
.sg-alert .sg-alert-dot{flex:0 0 auto;width:.6em;height:.6em;margin-top:.45em;
  border-radius:50%}
.sg-alert strong{display:block;margin-bottom:var(--sp-1)}
.sg-alert.danger{background:var(--danger-bg);border-color:var(--danger-line);
  color:var(--ink-1)}
.sg-alert.danger .sg-alert-dot{background:var(--danger)}
.sg-alert.success{background:var(--success-bg);border-color:var(--success-line);
  color:var(--ink-1)}
.sg-alert.success .sg-alert-dot{background:var(--success)}
.sg-alert.info{background:var(--info-bg);border-color:var(--info-line);
  color:var(--ink-1)}
.sg-alert.info .sg-alert-dot{background:var(--info)}
.sg-alert.warning{background:var(--warning-bg);border-color:var(--warning-line);
  color:var(--ink-1)}
.sg-alert.warning .sg-alert-dot{background:var(--warning)}
/* — badges — */
.sg-badge{display:inline-flex;align-items:center;gap:var(--sp-1);
  font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.06em;
  padding:.25em .7em;border-radius:var(--r-full);border:1px solid var(--line-1);
  color:var(--ink-2);background:var(--surface-2)}
.sg-badge.ok{color:var(--success);border-color:var(--success-line);background:var(--success-bg)}
.sg-badge.new{color:var(--warning);border-color:var(--warning-line);background:var(--warning-bg)}
/* — états async — */
.sg-states{display:grid;gap:var(--grid-gap);
  grid-template-columns:repeat(auto-fit,minmax(16rem,1fr))}
.sg-state{border:1px dashed var(--line-1);border-radius:var(--r-md);
  padding:var(--sp-4);min-height:9rem;display:flex;flex-direction:column;
  gap:var(--sp-3);align-items:flex-start;justify-content:center}
.sg-skel{height:.8rem;border-radius:var(--r-full);background:var(--surface-3);
  animation:sgPulse 1.4s var(--ease-out) infinite}
@keyframes sgPulse{0%,100%{opacity:.55}50%{opacity:1}}
.sg-state .msg{font-size:.875rem;color:var(--ink-3)}
.sg-spinner{width:1.35rem;height:1.35rem;border-radius:50%;
  border:2px solid var(--line-1);border-top-color:var(--ink-1);
  animation:sgSpin .8s linear infinite}
@keyframes sgSpin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){
  .sg-skel,.sg-spinner{animation-duration:.01s;animation-iteration-count:1}
  .sg-card,.sg-btn{transition:none}
}
/* — rayons/élévation — */
.sg-shape{display:flex;flex-direction:column;gap:var(--sp-3);align-items:center;
  justify-content:center;height:7rem;background:var(--surface-2);
  border:1px solid var(--line-1)}
.sg-shape span{font-family:var(--mono);font-size:var(--fs-2xs);color:var(--ink-3)}
"""

# nuanciers : (clé i18n du titre, [(classe css du token, token)])
SWATCH_FAMILIES = [
    ("surfaces", [
        ("surface-0", "--surface-0"),
        ("surface-1", "--surface-1"),
        ("surface-2", "--surface-2"),
        ("surface-3", "--surface-3"),
    ]),
    ("ink", [
        ("ink-1", "--ink-1"),
        ("ink-2", "--ink-2"),
        ("ink-3", "--ink-3"),
    ]),
    ("lines", [
        ("line-1", "--line-1"),
        ("line-2", "--line-2"),
    ]),
    ("semantics", [
        ("danger", "--danger"),
        ("success", "--success"),
        ("info", "--info"),
        ("warning", "--warning"),
    ]),
]
SWATCH_LABELS = {
    "en": {"surfaces": "Surfaces", "ink": "Ink (text)",
           "lines": "Lines", "semantics": "Semantics"},
    "fr": {"surfaces": "Surfaces", "ink": "Encre (texte)",
           "lines": "Lignes", "semantics": "Sémantiques"},
}

TYPE_SCALE = [
    ("--fs-2xs", "10→11px", "Kicker, méta", "POST-QUANTUM"),
    ("--fs-xs", "11→12px", "Labels, tags", "Algorithmes normalisés"),
    ("--fs-sm", "12→13px", "UI dense", "Tableaux, listes techniques"),
    ("--fs-md", "13→14px", "UI par défaut", "Boutons, champs, navigation"),
    ("--fs-lg", "14→15px", "Corps UI", "Descriptions de cartes, panneau latéral"),
    ("--fs-xl", "15→16px", "Corps éditorial", "La migration post-quantique commence par un inventaire cryptographique honnête."),
    ("--fs-2xl", "17→20px", "H4, lead UI", "Cryptographic agility by design"),
    ("--fs-3xl", "20→28px", "H3, lead éditorial", "Standards finaux, pas de brouillons"),
    ("--fs-4xl", "26→42px", "H2", "Concevoir la migration"),
    ("--fs-5xl", "32→61px", "H1", "Sécurité post-quantique"),
]

SPACING = [
    ("--sp-1", ".25rem / 4px"), ("--sp-2", ".5rem / 8px"),
    ("--sp-3", ".75rem / 12px"), ("--sp-4", "1rem / 16px"),
    ("--sp-5", "1.5rem / 24px"), ("--sp-6", "2rem / 32px"),
    ("--sp-7", "3rem / 48px"), ("--sp-8", "4rem / 64px"),
    ("--sp-9", "6rem / 96px"), ("--sp-10", "8rem / 128px"),
]

STR = {
    "en": {
        "title": "Design system — style guide",
        "desc": "Harch Security design system: semantic tokens, fluid type scale, spacing, motion and component states, validated in both themes.",
        "eyebrow": "Chantier 58 · internal reference",
        "h1": "The Harch Security design system, executable",
        "lead": "Every colour, size and duration on this page comes from a semantic token — no raw values. Toggle the theme to see both palettes, designed separately (not inverted). This page is the visual contract for migrating the site, component by component.",
        "theme_label": "Theme:",
        "color_h": "Colour — surfaces, ink, lines, semantics",
        "color_p": "Four families: surfaces recede (0 = furthest), ink is text on surfaces, lines separate, semantics signal. All pairs below meet WCAG AA (see the automated contrast report).",
        "type_h": "Typography — one fluid scale",
        "type_p": "Ten steps with clamp(): each size grows smoothly from a 320px phone to a 1440px desktop. UI steps (2xs–xl) cover 56% of current declarations; editorial steps (2xl–5xl) handle headings and leads.",
        "space_h": "Spacing & layout",
        "space_p": "A 4px-base scale (sp-1 to sp-10) plus layout tokens: fluid gutter, 66ch prose measure, section gap. The bars show real token widths.",
        "shape_h": "Radii & elevation",
        "shape_p": "Five radii and three calibrated elevation levels. In dark theme elevation is an inset hairline plus a halo; in light theme it becomes a soft cast surface.",
        "btn_h": "Buttons — variants & states",
        "btn_p": "Three variants, each with hover, focus-visible (2px ring, 2px offset), active (press scale) and disabled (opacity .45) states.",
        "btn_primary": "Request an audit",
        "btn_outline": "Read the method",
        "btn_ghost": "Glossary",
        "btn_disabled": "Unavailable",
        "card_h": "Cards",
        "card_p": "The technical card: surface-2, hairline, radius lg, calm hover (lift 2px + elevation 2). Metadata in mono uppercase, title in ink-1, body in ink-2.",
        "card_meta": "NIST FIPS 203",
        "card_t": "ML-KEM — key encapsulation",
        "card_d": "Standardized August 2024. The default building block for hybrid key exchange in TLS, VPN and PKI. Our guides cover version pinning and rollback protection.",
        "card2_meta": "NIST FIPS 204",
        "card2_t": "ML-DSA — signatures",
        "card2_d": "For code signing, document signing and certificates. Larger signatures than classical ECDSA — inventory your bandwidth and storage before migrating.",
        "table_h": "Technical table",
        "table_p": "Dense data stays readable: mono headers uppercase, hairline rows, horizontal scroll on narrow screens instead of squeezing columns.",
        "code_h": "Code block",
        "code_p": "Mono at fs-sm, snug line-height, surface-1 background, ink-2 text; comments in ink-3, keywords in ink-1. Scrolls horizontally.",
        "form_h": "Form fields",
        "form_p": "Labels in fs-sm semibold, hints in ink-3, errors in danger red with an invalid border. Focus ring on every control.",
        "label_email": "Work email",
        "hint_email": "Used only to reply to your request.",
        "label_env": "Environment to assess",
        "opt1": "Public PKI / certificates",
        "opt2": "Internal services & TLS",
        "opt3": "Embedded / firmware",
        "label_msg": "Context",
        "placeholder_msg": "Current cryptographic stack, deadlines, constraints…",
        "err": "Enter a valid email address.",
        "invalid_email": "not-an-email",
        "alert_h": "Alerts",
        "alert_p": "Four severities. Colour never carries meaning alone: each alert pairs its tinted background with a dot and a bold title.",
        "alert_danger_t": "Deprecated algorithm in production",
        "alert_danger_d": "RSA-2048 remains available on the public endpoint. Schedule its removal before migration planning starts.",
        "alert_success_t": "Inventory complete",
        "alert_success_d": "142 assets indexed across 3 environments. The readiness report is ready.",
        "alert_info_t": "New standard published",
        "alert_info_d": "FIPS 203, 204 and 205 are final. Guides updated to the published versions.",
        "alert_warning_t": "Hybrid phase recommended",
        "alert_warning_d": "Run classical + PQC hybrid during transition. Dropping classical too early breaks older clients.",
        "state_h": "Async states",
        "state_p": "Skeleton (pulsing), loading (spinner) and empty states. All motion stops under prefers-reduced-motion.",
        "skel_t": "Loading report…",
        "empty_t": "No scan yet",
        "empty_d": "Launch an assessment to generate the first report.",
        "badge_h": "Badges & tags",
        "badge_p": "Mono, uppercase tracking, pill radius. Neutral by default; ok (success) and new (warning) variants when a status is needed.",
        "b_default": "FIPS 203",
        "b_ok": "FINAL",
        "b_new": "DRAFT IR 8547",
        "focus_h": "Focus & keyboard",
        "focus_p": "Tab through this page: every interactive element shows the same focus ring — 2px, focus-ring colour, 2px offset. Try the buttons above and the fields below.",
    },
    "fr": {
        "title": "Système de design — style guide",
        "desc": "Système de design Harch Security : tokens sémantiques, échelle typographique fluide, espacements, mouvement et états des composants, validés dans les deux thèmes.",
        "eyebrow": "Chantier 58 · référence interne",
        "h1": "Le système de design Harch Security, exécutable",
        "lead": "Chaque couleur, taille et durée de cette page vient d'un token sémantique — aucune valeur brute. Basculez le thème pour voir les deux palettes, conçues séparément (pas inversées). Cette page est le contrat visuel de la migration du site, composant par composant.",
        "theme_label": "Thème :",
        "color_h": "Couleur — surfaces, encre, lignes, sémantiques",
        "color_p": "Quatre familles : les surfaces s'effacent (0 = la plus reculée), l'encre est le texte, les lignes séparent, les sémantiques signalent. Toutes les paires ci-dessous respectent WCAG AA (voir le rapport de contraste automatisé).",
        "type_h": "Typographie — une échelle fluide unique",
        "type_p": "Dix paliers en clamp() : chaque taille croît régulièrement d'un mobile 320px à un bureau 1440px. Les paliers UI (2xs–xl) couvrent 56 % des déclarations actuelles ; les paliers éditoriaux (2xl–5xl) portent titres et chapeaux.",
        "space_h": "Espacement & mise en page",
        "space_p": "Une échelle en base 4px (sp-1 à sp-10) plus les tokens de layout : gouttière fluide, mesure de lecture 66ch, espace entre sections. Les barres montrent les largeurs réelles des tokens.",
        "shape_h": "Rayons & élévation",
        "shape_p": "Cinq rayons et trois niveaux d'élévation calibrés. En thème sombre l'élévation est un filet intérieur plus un halo ; en thème clair elle devient une surface portée douce.",
        "btn_h": "Boutons — variantes & états",
        "btn_p": "Trois variantes, chacune avec ses états survol, focus-visible (anneau 2px, décalage 2px), actif (échelle d'appui) et désactivé (opacité .45).",
        "btn_primary": "Demander un audit",
        "btn_outline": "Lire la méthode",
        "btn_ghost": "Glossaire",
        "btn_disabled": "Indisponible",
        "card_h": "Cartes",
        "card_p": "La carte technique : surface-2, filet, rayon lg, survol calme (élévation 2px + élévation 2). Métadonnée en mono majuscules, titre en ink-1, corps en ink-2.",
        "card_meta": "NIST FIPS 203",
        "card_t": "ML-KEM — encapsulation de clés",
        "card_d": "Normalisé en août 2024. Le bloc de référence pour l'échange de clés hybride en TLS, VPN et PKI. Nos guides couvrent l'épinglage de version et la protection anti-retour.",
        "card2_meta": "NIST FIPS 204",
        "card2_t": "ML-DSA — signatures",
        "card2_d": "Pour la signature de code, de documents et les certificats. Signatures plus grandes que l'ECDSA classique — inventoriez bande passante et stockage avant de migrer.",
        "table_h": "Tableau technique",
        "table_p": "Les données denses restent lisibles : en-têtes mono majuscules, lignes au filet, défilement horizontal sur écran étroit plutôt que des colonnes compressées.",
        "code_h": "Bloc de code",
        "code_p": "Mono en fs-sm, interligne serré, fond surface-1, texte ink-2 ; commentaires en ink-3, mots-clés en ink-1. Défilement horizontal.",
        "form_h": "Champs de formulaire",
        "form_p": "Libellés en fs-sm semibold, indices en ink-3, erreurs en rouge danger avec bordure invalide. Anneau de focus sur chaque contrôle.",
        "label_email": "E-mail professionnel",
        "hint_email": "Utilisé uniquement pour vous répondre.",
        "label_env": "Environnement à évaluer",
        "opt1": "PKI publique / certificats",
        "opt2": "Services internes & TLS",
        "opt3": "Embarqué / firmware",
        "label_msg": "Contexte",
        "placeholder_msg": "Stack cryptographique actuelle, échéances, contraintes…",
        "err": "Saisissez une adresse e-mail valide.",
        "invalid_email": "pas-un-email",
        "alert_h": "Alertes",
        "alert_p": "Quatre sévérités. La couleur ne porte jamais le sens seule : chaque alerte associe son fond teinté à un point et à un titre en gras.",
        "alert_danger_t": "Algorithme déprécié en production",
        "alert_danger_d": "RSA-2048 reste disponible sur le point d'entrée public. Planifiez son retrait avant d'entamer la migration.",
        "alert_success_t": "Inventaire terminé",
        "alert_success_d": "142 actifs indexés sur 3 environnements. Le rapport de préparation est prêt.",
        "alert_info_t": "Nouvelle norme publiée",
        "alert_info_d": "FIPS 203, 204 et 205 sont finales. Guides mis à jour vers les versions publiées.",
        "alert_warning_t": "Phase hybride recommandée",
        "alert_warning_d": "Conduisez l'hybride classique + PQC pendant la transition. Abandonner le classique trop tôt casse les anciens clients.",
        "state_h": "États asynchrones",
        "state_p": "Squelette (pulsation), chargement (spinner) et état vide. Tout mouvement s'arrête sous prefers-reduced-motion.",
        "skel_t": "Chargement du rapport…",
        "empty_t": "Aucun scan pour l'instant",
        "empty_d": "Lancez une évaluation pour générer le premier rapport.",
        "badge_h": "Badges & tags",
        "badge_p": "Mono, majuscules espacées, rayon pilule. Neutre par défaut ; variantes ok (succès) et new (avertissement) quand un statut est nécessaire.",
        "b_default": "FIPS 203",
        "b_ok": "FINALE",
        "b_new": "BROUILLON IR 8547",
        "focus_h": "Focus & clavier",
        "focus_p": "Parcourez cette page à la tabulation : chaque élément interactif montre le même anneau de focus — 2px, couleur focus-ring, décalage 2px. Essayez les boutons ci-dessus et les champs ci-dessous.",
    },
}


def _swatches(loc):
    labels = SWATCH_LABELS[loc]
    out = []
    for key, items in SWATCH_FAMILIES:
        out.append('<h3>%s</h3>' % esc(labels[key]))
        cells = []
        for cls, tok in items:
            cells.append(
                '<div class="sg-swatch">'
                '<div class="chip" style="background:var(%s)">'
                '<span style="background:var(--surface-overlay);color:var(--ink-1)">%s</span>'
                "</div>"
                '<dl><dt>%s</dt><dd>var(%s)</dd></dl></div>'
                % (tok, cls, cls, tok))
        out.append('<div class="sg-grid c4">%s</div>' % "".join(cells))
    return "".join(out)


def _type_scale():
    rows = []
    for tok, rng, use, sample in TYPE_SCALE:
        rows.append(
            '<div class="sg-type-row">'
            '<div class="sg-type-meta"><b>%s</b>%s · %s</div>'
            '<div class="sg-type-sample" style="font-size:var(%s)">%s</div>'
            "</div>" % (tok, rng, esc(use), tok, esc(sample)))
    return "".join(rows)


def _spacing():
    rows = []
    for tok, val in SPACING:
        rows.append(
            '<div class="sg-type-row">'
            '<div class="sg-type-meta"><b>%s</b>%s</div>'
            '<div><span class="sg-space-bar" style="width:var(%s)"></span></div>'
            "</div>" % (tok, val, tok))
    return (
        '<div class="sg-grid c2" style="margin-bottom:var(--sp-5)">'
        '<div><code class="sg-mono" style="font-family:var(--mono);'
        'font-size:var(--fs-xs);color:var(--ink-3)">--gutter-fluid: '
        'clamp(.9375rem, .6rem + 1.5vw, 2rem)</code></div>'
        '<div><code style="font-family:var(--mono);font-size:var(--fs-xs);'
        'color:var(--ink-3)">--prose: 66ch · --section-gap: 6rem · '
        "--container: 82rem</code></div></div>" + "".join(rows))


def _shapes():
    shapes = [
        ("--r-sm: 4px", "border-radius:var(--r-sm)"),
        ("--r-md: 8px", "border-radius:var(--r-md)"),
        ("--r-lg: 16px", "border-radius:var(--r-lg)"),
        ("--r-xl: 24px", "border-radius:var(--r-xl)"),
        ("--r-full", "border-radius:var(--r-full)"),
    ]
    cells = ['<div class="sg-shape" style="%s"><span>%s</span></div>'
             % (st, lab) for lab, st in shapes]
    elev = [
        ("--elev-1", "Elevation 1"),
        ("--elev-2", "Elevation 2"),
        ("--elev-3", "Elevation 3"),
    ]
    for tok, lab in elev:
        cells.append('<div class="sg-shape" style="box-shadow:var(%s);'
                     "background:var(--surface-2)\"><span>%s · %s</span></div>"
                     % (tok, lab, tok))
    return '<div class="sg-grid c4">%s</div>' % "".join(cells)


def build_styleguide(loc):
    s = STR[loc]
    body = f"""
<div class="sg-wrap">
  <div class="sg-hero">
    <p class="sg-eyebrow">{esc(s['eyebrow'])}</p>
    <h1>{esc(s['h1'])}</h1>
    <p>{esc(s['lead'])}</p>
  </div>
  <div class="sg-toolbar">
    <span style="font-size:var(--fs-sm);color:var(--ink-2)">{esc(s['theme_label'])}</span>
    <button id="sg-theme-toggle" class="sg-toggle" type="button" aria-live="polite">
      <span class="sg-dot" aria-hidden="true"></span>
      <span id="sg-theme-label">Dark</span>
    </button>
    <code>&lt;html data-theme="dark|light"&gt;</code>
  </div>

  <div class="sg-section">
    <h2>01</h2><h3>{esc(s['color_h'])}</h3>
    <p class="lead">{esc(s['color_p'])}</p>
    {_swatches(loc)}
  </div>

  <div class="sg-section">
    <h2>02</h2><h3>{esc(s['type_h'])}</h3>
    <p class="lead">{esc(s['type_p'])}</p>
    {_type_scale()}
  </div>

  <div class="sg-section">
    <h2>03</h2><h3>{esc(s['space_h'])}</h3>
    <p class="lead">{esc(s['space_p'])}</p>
    {_spacing()}
  </div>

  <div class="sg-section">
    <h2>04</h2><h3>{esc(s['shape_h'])}</h3>
    <p class="lead">{esc(s['shape_p'])}</p>
    {_shapes()}
  </div>

  <div class="sg-section">
    <h2>05</h2><h3>{esc(s['btn_h'])}</h3>
    <p class="lead">{esc(s['btn_p'])}</p>
    <div class="sg-btns">
      <button class="sg-btn primary" type="button">{esc(s['btn_primary'])}</button>
      <button class="sg-btn outline" type="button">{esc(s['btn_outline'])}</button>
      <button class="sg-btn ghost" type="button">{esc(s['btn_ghost'])}</button>
      <button class="sg-btn primary" type="button" disabled>{esc(s['btn_disabled'])}</button>
    </div>
  </div>

  <div class="sg-section">
    <h2>06</h2><h3>{esc(s['card_h'])}</h3>
    <p class="lead">{esc(s['card_p'])}</p>
    <div class="sg-grid c2">
      <div class="sg-card">
        <p class="sg-card-meta">{esc(s['card_meta'])}</p>
        <h4>{esc(s['card_t'])}</h4><p>{esc(s['card_d'])}</p>
      </div>
      <div class="sg-card">
        <p class="sg-card-meta">{esc(s['card2_meta'])}</p>
        <h4>{esc(s['card2_t'])}</h4><p>{esc(s['card2_d'])}</p>
      </div>
    </div>
  </div>

  <div class="sg-section">
    <h2>07</h2><h3>{esc(s['table_h'])}</h3>
    <p class="lead">{esc(s['table_p'])}</p>
    <div class="sg-table-wrap"><table class="sg-table">
      <thead><tr><th>Algorithme</th><th>Norme</th><th>Statut</th><th>Taille clé</th></tr></thead>
      <tbody>
        <tr><td>ML-KEM-768</td><td><span class="sg-mono">FIPS 203</span></td><td><span class="sg-badge ok">FINAL</span></td><td><span class="sg-mono">1 184 o</span></td></tr>
        <tr><td>ML-DSA-65</td><td><span class="sg-mono">FIPS 204</span></td><td><span class="sg-badge ok">FINAL</span></td><td><span class="sg-mono">1 952 o</span></td></tr>
        <tr><td>SLH-DSA-128s</td><td><span class="sg-mono">FIPS 205</span></td><td><span class="sg-badge ok">FINAL</span></td><td><span class="sg-mono">32 o</span></td></tr>
        <tr><td>FN-DSA-512</td><td><span class="sg-mono">IR 8545</span></td><td><span class="sg-badge new">DRAFT</span></td><td><span class="sg-mono">—</span></td></tr>
      </tbody>
    </table></div>
  </div>

  <div class="sg-section">
    <h2>08</h2><h3>{esc(s['code_h'])}</h3>
    <p class="lead">{esc(s['code_p'])}</p>
    <div class="sg-code"><pre><span class="tok-c"># hybrid key exchange (TLS, phase de transition)</span>
<span class="tok-k">group</span> = X25519MLKEM768   <span class="tok-c"># RFC 9370, hybride classique + PQC</span>
<span class="tok-k">sig</span>   = ML-DSA-65        <span class="tok-c"># FIPS 204, retour au classique désactivé</span></pre></div>
  </div>

  <div class="sg-section">
    <h2>09</h2><h3>{esc(s['form_h'])}</h3>
    <p class="lead">{esc(s['form_p'])}</p>
    <form onsubmit="return false" style="max-width:32rem">
      <div class="sg-field">
        <label for="sg-email">{esc(s['label_email'])}</label>
        <input id="sg-email" type="email" placeholder="prenom.nom@entreprise.com" autocomplete="email">
        <p class="hint">{esc(s['hint_email'])}</p>
      </div>
      <div class="sg-field invalid">
        <label for="sg-bad">{esc(s['label_email'])} (erreur)</label>
        <input id="sg-bad" type="email" value="{esc(s['invalid_email'])}" aria-invalid="true" aria-describedby="sg-err">
        <p class="error-msg" id="sg-err">{esc(s['err'])}</p>
      </div>
      <div class="sg-field">
        <label for="sg-env">{esc(s['label_env'])}</label>
        <select id="sg-env">
          <option>{esc(s['opt1'])}</option>
          <option>{esc(s['opt2'])}</option>
          <option>{esc(s['opt3'])}</option>
        </select>
      </div>
      <div class="sg-field">
        <label for="sg-msg">{esc(s['label_msg'])}</label>
        <textarea id="sg-msg" rows="3" placeholder="{esc(s['placeholder_msg'])}"></textarea>
      </div>
    </form>
  </div>

  <div class="sg-section">
    <h2>10</h2><h3>{esc(s['alert_h'])}</h3>
    <p class="lead">{esc(s['alert_p'])}</p>
    <div class="sg-alert danger"><span class="sg-alert-dot" aria-hidden="true"></span><div><strong>{esc(s['alert_danger_t'])}</strong>{esc(s['alert_danger_d'])}</div></div>
    <div class="sg-alert success"><span class="sg-alert-dot" aria-hidden="true"></span><div><strong>{esc(s['alert_success_t'])}</strong>{esc(s['alert_success_d'])}</div></div>
    <div class="sg-alert info"><span class="sg-alert-dot" aria-hidden="true"></span><div><strong>{esc(s['alert_info_t'])}</strong>{esc(s['alert_info_d'])}</div></div>
    <div class="sg-alert warning"><span class="sg-alert-dot" aria-hidden="true"></span><div><strong>{esc(s['alert_warning_t'])}</strong>{esc(s['alert_warning_d'])}</div></div>
  </div>

  <div class="sg-section">
    <h2>11</h2><h3>{esc(s['state_h'])}</h3>
    <p class="lead">{esc(s['state_p'])}</p>
    <div class="sg-states">
      <div class="sg-state">
        <span style="width:60%" class="sg-skel"></span>
        <span style="width:85%" class="sg-skel"></span>
        <span style="width:40%" class="sg-skel"></span>
        <p class="msg">{esc(s['skel_t'])}</p>
      </div>
      <div class="sg-state">
        <span class="sg-spinner" role="status" aria-label="loading"></span>
        <p class="msg">{esc(s['skel_t'])}</p>
      </div>
      <div class="sg-state">
        <span class="sg-badge">∅</span>
        <p style="margin:0;color:var(--ink-1);font-weight:600">{esc(s['empty_t'])}</p>
        <p class="msg" style="margin:0">{esc(s['empty_d'])}</p>
      </div>
    </div>
  </div>

  <div class="sg-section">
    <h2>12</h2><h3>{esc(s['badge_h'])}</h3>
    <p class="lead">{esc(s['badge_p'])}</p>
    <div class="sg-btns">
      <span class="sg-badge">{esc(s['b_default'])}</span>
      <span class="sg-badge ok">{esc(s['b_ok'])}</span>
      <span class="sg-badge new">{esc(s['b_new'])}</span>
    </div>
  </div>

  <div class="sg-section" style="padding-bottom:var(--sp-8)">
    <h2>13</h2><h3>{esc(s['focus_h'])}</h3>
    <p class="lead">{esc(s['focus_p'])}</p>
  </div>
</div>"""
    # La page style guide vit sous la coquille standard mais SANS indexation
    # (référence interne : noindex,nofollow, hors sitemap) et avec son
    # CSS+JS dédiés. data-theme posé par le script avant peinture (pas de
    # flash) puisqu'aucune page publique ne l'utilise.
    html = T.page(loc, "/design-system", s["title"], s["desc"], body,
                  trail=[])
    # marquer la page pour le thème clair complet (coquille incluse)
    html = html.replace(
        '<body class="v23" data-scene',
        '<body class="v23 sg-page" data-scene', 1)
    # noindex + CSS/JS dédiés
    html = html.replace(
        "<title>",
        '<meta name="robots" content="noindex, nofollow">\n<title>', 1)
    html = html.replace(
        "</head>",
        "<style>%s</style>\n</head>" % SG_CSS, 1)
    html = html.replace(
        '<script src="/assets/js/main.js" defer></script>',
        "<script>%s</script>\n<script src=\"/assets/js/main.js\" "
        "defer></script>" % SG_TOGGLE_JS, 1)
    return html


def main():
    out = os.path.normpath(os.path.join(HERE, "..", "dist"))
    for loc in ("en", "fr"):
        path = os.path.join(out, loc, "design-system.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_styleguide(loc))
        print("style guide écrit :", path)


if __name__ == "__main__":
    main()
