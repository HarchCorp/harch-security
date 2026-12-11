# -*- coding: utf-8 -*-
"""Chantier 91 — couche CSS f91 « The Chain ».

Header minimal (A1), overlay plein écran (A2), footer-carte (A4),
advisory détachable (A5), fontes auto-hébergées (Archivo / Space
Grotesk / IBM Plex Mono). Référence : recherche Palantir chantier 90
(typographie mesurée — deux fontes de rôle, graisse 400 doctrine,
letter-spacing −2 % display / +8 % micro-caps ; nav overlay 3 colonnes
PS-060 ; footer-carte ~71 liens PS-059).

Portée : body.f91 (posé par template.py sur toutes les pages). La couche
ne touche AUCUNE règle existante — elle s'ajoute. Les composants morts
du v23 (.header, .nav, .mega, .nav-wrap…) restent dans le fichier mais
n'ont plus de DOM correspondant ; nettoyage documenté au prochain
chantier de dette.
"""

F91_CSS = r"""
/* ==========================================================================
   CHANTIER 91 — couche f91 « The Chain »
   header minimal · overlay plein écran · footer-carte · advisory détachable
   fontes auto-hébergées : Archivo (courant) · Space Grotesk (display)
   IBM Plex Mono (technique). Référence chantier 90 (PS-059/060/061).
   ========================================================================== */

/* ---------- 91.0 Fontes auto-hébergées (zéro requête tiers) ----------
   Deux fontes de rôle mesurées chez la référence : une « running » pour
   le courant, une « display » pour le monumental ET les micro-capitales.
   Harch : Archivo = running (Alliance No.1 role), Space Grotesk = display
   + micro-caps (No.2 role), Plex Mono = couche technique (sha256, code,
   télémétrie). 400/500 seulement — doctrine graisse 400 (mesurée). */

@font-face{
  font-family:'Archivo';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/Archivo-400-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'Archivo';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/Archivo-400-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}
@font-face{
  font-family:'Archivo';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/Archivo-500-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'Archivo';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/Archivo-500-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}
@font-face{
  font-family:'Space Grotesk';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/SpaceGrotesk-400-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'Space Grotesk';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/SpaceGrotesk-400-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}
@font-face{
  font-family:'Space Grotesk';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/SpaceGrotesk-500-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'Space Grotesk';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/SpaceGrotesk-500-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}
@font-face{
  font-family:'IBM Plex Mono';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/PlexMono-400-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'IBM Plex Mono';font-style:normal;font-weight:400;font-display:swap;
  src:url('/assets/fonts/PlexMono-400-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}
@font-face{
  font-family:'IBM Plex Mono';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/PlexMono-500-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}
@font-face{
  font-family:'IBM Plex Mono';font-style:normal;font-weight:500;font-display:swap;
  src:url('/assets/fonts/PlexMono-500-latin-ext.woff2') format('woff2');
  unicode-range:U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;
}

/* ---------- 91.1 Tokens f91 (portée .f91 = toutes les pages) ---------- */
.f91{
  --sans:'Archivo',system-ui,-apple-system,'Segoe UI',sans-serif;
  --display:'Space Grotesk','Archivo',system-ui,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SFMono-Regular',monospace;
  --acid:#d8f34a;           /* acide recalibré 91 : moins néon, plus signal */
  --hdr-h:4rem;             /* bandeau au repos : une ligne, pas un meuble */
}

/* Doctrine typographique mesurée (90-B) : display Space Grotesk, ls −2 %
   au-delà de 20px ; micro-caps mono +8 %. Hiérarchie par la taille. */
.f91 .t-hero,.f91 .hero h1,.f91 .t-page,.f91 .t-page-s{
  font-family:var(--display);font-weight:500;letter-spacing:-.02em;
}
.f91 .t-h2{font-family:var(--display);font-weight:500;letter-spacing:-.015em}
.f91 .eyebrow,.f91 .label{letter-spacing:.12em}
/* le display 91 respire : les géants montent d'un cran */
.f91 .t-hero,.f91 .hero h1{font-size:clamp(2.35rem,3.7vw,3.4rem);line-height:1.06}

/* ---------- 91.2 A5 — advisory détachable ----------
   Le canal « push » unique : l'échéance réglementaire réelle, sourcée
   du centre PQC. Bandeau noir pleine largeur AU-DESSUS du header —
   référence : bandeau d'annonce Palantir (observé 24/24 pages). */
.f91 .advisory{
  position:fixed;inset:0 0 auto 0;z-index:110;
  background:var(--surface-2);border-bottom:1px solid var(--line-1);
  font-size:var(--fs-sm);line-height:1.35;color:var(--ink-2);
}
.f91 .advisory-in{
  display:flex;align-items:center;gap:1rem;padding-block:.55rem;min-height:2.5rem;
}
.f91 .advisory-k{
  font-family:var(--mono);font-size:var(--fs-2xs);font-weight:500;
  letter-spacing:.14em;text-transform:uppercase;color:var(--acid);
  flex:none;padding-top:.15em;
}
.f91 .advisory-t{margin:0;flex:1;min-width:0}
.f91 .advisory-t a{color:var(--ink-1);text-decoration:none}
.f91 .advisory-t a:hover{color:var(--acid)}
.f91 .advisory-a{
  font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.06em;
  color:var(--acid);white-space:nowrap;
}
.f91 .advisory-x{
  flex:none;width:1.7rem;height:1.7rem;display:grid;place-items:center;
  background:none;border:1px solid transparent;border-radius:var(--r-sm);
  color:var(--ink-3);cursor:pointer;
  transition:color var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out);
}
.f91 .advisory-x:hover{color:var(--ink-1);border-color:var(--line-2)}
.f91 .advisory[hidden]{display:none}
/* décalage du chrome quand l'advisory est visible (JS pose --adv-h réel) */
body.has-advisory .hdr,
body.has-advisory .progress{top:var(--adv-h,2.6rem)}
body.has-advisory .hero{padding-top:calc(var(--hdr-h,4rem) + var(--adv-h,2.6rem) + clamp(2rem,5vh,4rem))}
body.has-advisory .page-hero{padding-top:calc(var(--hdr-h,4rem) + var(--adv-h,2.6rem) + clamp(1.4rem,3vw,2.8rem))}
body.has-advisory .breadcrumb{margin-top:calc(var(--hdr-h,4rem) + var(--adv-h,2.6rem))}
body.has-advisory .stack-card{top:calc(var(--hdr-h,4rem) + var(--adv-h,2.6rem) + 1.1rem + var(--i,0)*8.1rem)}

/* ---------- 91.3 A1 — header au repos = marque + contrôles ----------
   Fin des onglets au repos : le contenu commence au-dessus de la ligne
   de flottaison (référence : header 3 contrôles, 90-A). Le chrome ne
   devient solide qu'au défilement — un filet, pas un meuble. */
.f91 .hdr{
  position:fixed;inset:0 0 auto 0;z-index:100;height:var(--hdr-h,4rem);
  display:flex;align-items:center;
  transition:background .3s var(--ease-out),box-shadow .3s var(--ease-out),top .3s var(--ease-out);
}
.f91 .hdr::after{
  content:"";position:absolute;inset:auto 0 0 0;height:1px;opacity:0;
  background:var(--hairline);transition:opacity .3s var(--ease-out);
}
.f91 .hdr.is-solid{background:rgba(var(--ink-rgb),.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
.f91 .hdr.is-solid::after{opacity:1}
.f91 .hdr-in{
  width:100%;display:flex;align-items:center;justify-content:space-between;gap:1.25rem;
  max-width:var(--container);margin-inline:auto;padding-inline:var(--margin);
}
.f91 .hdr-brand{display:inline-flex;align-items:center;gap:.75rem;flex:none;min-width:0;color:var(--ink-1)}
.f91 .hdr-brand svg{width:2.2rem;height:2.2rem;flex:none}
.f91 .hdr-brand-txt{
  display:flex;flex-direction:column;gap:.1rem;min-width:0;
  font-family:var(--display);font-size:1.0625rem;font-weight:500;
  letter-spacing:-.01em;line-height:1;white-space:nowrap;
}
.f91 .hdr-brand-txt em{font-style:normal;font-weight:400;opacity:.8}
.f91 .hdr-meta{
  font-family:var(--mono);font-size:var(--fs-2xs);font-weight:400;
  letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
}
.f91 .hdr-brand:hover .hdr-brand-txt{color:var(--acid)}
/* contrôles */
.f91 .hdr-ctl{display:flex;align-items:center;gap:.55rem;flex:none}
.f91 .hdr-lang{
  font-family:var(--mono);font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-2);border:0;background:none;padding:.45rem .6rem;border-radius:var(--r-sm);
  transition:color var(--dur-fast) var(--ease-out),background var(--dur-fast) var(--ease-out);
}
.f91 .hdr-lang:hover{color:var(--ink-1);background:rgba(var(--ivory-rgb),.07)}
.f91 .hdr .theme-toggle{
  border:0;background:none;width:2.2rem;height:2.2rem;border-radius:var(--r-sm);
}
.f91 .hdr .theme-toggle:hover{border:0;background:rgba(var(--ivory-rgb),.07)}
.f91 .hdr-btn{
  font-family:var(--mono);font-size:.75rem;font-weight:500;
  letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-2);background:none;border:0;cursor:pointer;
  padding:.55rem .7rem;border-radius:var(--r-sm);white-space:nowrap;
  transition:color var(--dur-fast) var(--ease-out),background var(--dur-fast) var(--ease-out);
}
.f91 .hdr-btn:hover{color:var(--ink-1);background:rgba(var(--ivory-rgb),.07)}
.f91 .hdr-btn--solid{
  color:var(--ink-1);background:rgba(var(--ivory-rgb),.1);
  border:1px solid var(--line-2);padding:.55rem 1rem;
}
.f91 .hdr-btn--solid:hover{background:var(--acid);border-color:var(--acid);color:var(--ink-1)}
.f91 .hdr-btn--menu{display:inline-flex;align-items:center;gap:.6rem;color:var(--ink-1)}
.f91 .menu-g{display:inline-flex;flex-direction:column;gap:3px;width:.9rem}
.f91 .menu-g i{display:block;height:1.5px;background:currentColor;transition:transform .25s var(--ease-out),width .25s var(--ease-out)}
.f91 .hdr-btn--menu:hover .menu-g i:nth-child(2){width:70%}

/* ---------- 91.4 A2 — overlay « The Chain » ----------
   Plein écran au-dessus de la page (référence PS-060/061) : 3 zones —
   navigation (liens géants numérotés, sous-liens ↳ révélés au survol
   ET pour la section courante), preuve vivante (compteurs réels du
   registre), liens rapides. Filets horizontaux entre zones. ESC ferme. */
.f91 .nav-ov{
  position:fixed;inset:0;z-index:180;background:var(--surface-0);
  display:flex;flex-direction:column;
  opacity:0;visibility:hidden;pointer-events:none;
  transition:opacity .28s var(--ease-out),visibility .28s;
}
.f91 .nav-ov.is-open{opacity:1;visibility:visible;pointer-events:auto}
.f91 .nav-ov::before{           /* grille de précision, très discrète */
  content:"";position:absolute;inset:0;pointer-events:none;opacity:.045;
  background-image:
    linear-gradient(var(--paper) .5px,transparent .5px),
    linear-gradient(90deg,var(--paper) .5px,transparent .5px);
  background-size:6rem 6rem;
}
/* barre haute */
.f91 .nav-ov-bar{flex:none;border-bottom:1px solid var(--hairline)}
.f91 .nav-ov-in{
  max-width:var(--container);margin-inline:auto;padding-inline:var(--margin);
  height:var(--hdr-h,4rem);display:flex;align-items:center;justify-content:space-between;
}
.f91 .nav-ov-brand{display:inline-flex;align-items:center;gap:.7rem;color:var(--ink-1)}
.f91 .nav-ov-brand svg{width:2.2rem;height:2.2rem}
.f91 .nav-ov-brand-t{font-family:var(--display);font-size:1.0625rem;font-weight:500}
.f91 .nav-ov-brand-t em{font-style:normal;font-weight:400;opacity:.8}
.f91 .nav-ov-close{
  font-family:var(--mono);font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-2);background:none;border:0;cursor:pointer;
  display:inline-flex;align-items:center;gap:.55rem;padding:.6rem .7rem;border-radius:var(--r-sm);
  transition:color var(--dur-fast) var(--ease-out),background var(--dur-fast) var(--ease-out);
}
.f91 .nav-ov-close:hover{color:var(--ink-1);background:rgba(var(--ivory-rgb),.07)}
.f91 .nav-ov-close span{font-size:1.05rem;line-height:1;color:var(--ink-1)}
/* grille 3 zones */
.f91 .nav-ov-grid{
  flex:1;min-height:0;overflow:auto;
  max-width:var(--container);margin-inline:auto;width:100%;
  padding:clamp(1.6rem,4vh,3.2rem) var(--margin) clamp(1.2rem,3vh,2.4rem);
  display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr) minmax(0,.9fr);
  gap:clamp(1.8rem,3.5vw,3.6rem);
}
.f91 .nav-ov-k{
  font-family:var(--mono);font-size:var(--fs-2xs);font-weight:500;
  letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);
  margin:0 0 1.1rem;display:flex;align-items:center;gap:.55em;
}
.f91 .nav-ov-k::before{content:"";width:.55em;height:.55em;background:var(--acid);flex:none}
/* liens géants */
.f91 .nav-ov-items{list-style:none;margin:0;padding:0}
.f91 .nav-ov-it{border-bottom:1px solid var(--hairline)}
.f91 .nav-ov-it:first-child{border-top:1px solid var(--hairline)}
.f91 .nav-ov-a{
  display:flex;align-items:baseline;gap:1rem;
  padding:.62rem .2rem;color:var(--ink-1);
  transition:color var(--dur-fast) var(--ease-out),padding-left var(--dur-fast) var(--ease-out);
}
.f91 .nav-ov-n{
  font-family:var(--mono);font-size:var(--fs-xs);font-weight:400;
  letter-spacing:.06em;color:var(--ink-3);flex:none;width:1.7rem;
}
.f91 .nav-ov-t{
  font-family:var(--display);font-size:clamp(1.45rem,2.5vw,2rem);
  font-weight:400;letter-spacing:-.02em;line-height:1.12;
}
.f91 .nav-ov-a:hover{color:var(--acid);padding-left:.55rem}
.f91 .nav-ov-a[aria-current="true"] .nav-ov-t{color:var(--acid)}
/* sous-liens ↳ : révélés pour la section courante ; ailleurs, au
   survol/focus de l'item (desktop) — jamais au clavier caché */
.f91 .nav-ov-sub{
  list-style:none;margin:0 0 .55rem;padding:0 0 0 2.7rem;
  display:none;
}
.f91 .nav-ov-sub li+li{margin-top:.12rem}
.f91 .nav-ov-sub a{
  display:inline-flex;align-items:baseline;gap:.55em;
  font-size:var(--fs-md);color:var(--ink-3);padding:.14rem 0;
  transition:color var(--dur-fast) var(--ease-out);
}
.f91 .nav-ov-sub .n{color:var(--ink-3);opacity:.6;font-size:.8em}
.f91 .nav-ov-sub a:hover{color:var(--ink-1)}
.f91 .nav-ov-sub a:hover .n{color:var(--acid)}
@media (hover:hover){
  .f91 .nav-ov-it:hover .nav-ov-sub,
  .f91 .nav-ov-it:focus-within .nav-ov-sub{display:block}
}
.f91 .nav-ov-it.is-cur .nav-ov-sub{display:block}
/* preuve vivante */
.f91 .nav-ov-proof-box{
  border:1px solid var(--hairline);border-radius:var(--r-md);
  background:var(--surface-1);padding:1.1rem 1.15rem;
  display:flex;flex-direction:column;gap:.9rem;
}
.f91 .nav-ov-proof-n{display:flex;align-items:baseline;justify-content:space-between;gap:1rem}
.f91 .nav-ov-proof-n b{
  font-family:var(--display);font-weight:400;font-size:1.5rem;
  letter-spacing:-.02em;color:var(--ink-1);
}
.f91 .nav-ov-proof-n span{
  font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.1em;
  text-transform:uppercase;color:var(--ink-3);
}
.f91 .nav-ov-proof-src{
  margin:0;font-family:var(--mono);font-size:var(--fs-2xs);
  letter-spacing:.04em;color:var(--ink-3);line-height:1.5;
}
.f91 .nav-ov-proof-cta{
  font-family:var(--mono);font-size:var(--fs-xs);letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-1);text-decoration:none;
  border-bottom:1px solid var(--line-2);padding-bottom:.25rem;width:max-content;
}
.f91 .nav-ov-proof-cta:hover{color:var(--acid);border-color:var(--acid)}
.f91 .nav-ov-proof-cta--scan{color:var(--acid);border-color:var(--acid)}
/* liens rapides */
.f91 .nav-ov-ql{list-style:none;margin:0;padding:0}
.f91 .nav-ov-ql li+li{margin-top:.45rem}
.f91 .nav-ov-ql a{
  font-size:var(--fs-lg);color:var(--ink-2);text-decoration:none;
  display:inline-flex;align-items:baseline;gap:.5em;
  transition:color var(--dur-fast) var(--ease-out);
}
.f91 .nav-ov-ql a:hover{color:var(--ink-1)}
.f91 .nav-ov-ql a::after{
  content:"";width:.6em;height:.6em;opacity:0;margin-left:.1em;
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23d8f34a' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7l10 10M17 9v8H9'/%3E%3C/svg%3E") center/contain no-repeat;
  transition:opacity var(--dur-fast) var(--ease-out);
}
.f91 .nav-ov-ql a:hover::after{opacity:1}
/* bandeau de gouvernance */
.f91 .nav-ov-gov{flex:none;border-top:1px solid var(--hairline)}
.f91 .nav-ov-gov-in{
  max-width:var(--container);margin-inline:auto;padding-inline:var(--margin);
  min-height:3rem;display:flex;align-items:center;justify-content:space-between;gap:1.4rem;
  font-family:var(--mono);font-size:var(--fs-2xs);letter-spacing:.08em;
  text-transform:uppercase;color:var(--ink-3);flex-wrap:wrap;padding-block:.6rem;
}
.f91 .nav-ov-gov-in a{color:var(--ink-3);text-decoration:none}
.f91 .nav-ov-gov-in a:hover{color:var(--ink-1)}
/* animation d'entrée : les liens défilent en cascade sobre */
.f91 .nav-ov.is-open .nav-ov-it{animation:f91NavIn .5s var(--ease-out) both}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(2){animation-delay:.03s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(3){animation-delay:.06s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(4){animation-delay:.09s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(5){animation-delay:.12s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(6){animation-delay:.15s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(7){animation-delay:.18s}
.f91 .nav-ov.is-open .nav-ov-it:nth-child(8){animation-delay:.21s}
@keyframes f91NavIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  .f91 .nav-ov.is-open .nav-ov-it{animation:none}
}

/* ---------- 91.5 A4 — footer-carte ----------
   Le footer devient la carte RÉELLE du site (~60 liens vérifiés,
   6 colonnes). Référence PS-059 : 4 colonnes ~71 liens. Densité plus
   élevée que l'ancien footer 6 colonnes creuses : filets, pas de cartons. */
.f91 .footer--map{background:var(--surface-0)}
.f91 .footer--map .footer-grid{
  grid-template-columns:minmax(0,.9fr) minmax(0,4fr);
  gap:clamp(2rem,4vw,4rem);padding-bottom:2.4rem;
}
.f91 .footer-cols--map{
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));
  gap:2.2rem 1.6rem;align-content:start;
}
.f91 .footer--map .footer-h{margin-bottom:.85rem}
.f91 .footer--map .footer-col ul{gap:.3rem}
.f91 .footer--map .footer-col a{
  font-size:var(--fs-md);line-height:1.5;color:var(--ink-3);
}
.f91 .footer--map .footer-col a:hover{color:var(--ink-1)}
.f91 .footer-tag{max-width:16rem}
@media (max-width:1350px){
  .f91 .footer-cols--map{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:899px){
  .f91 .footer--map .footer-grid{grid-template-columns:1fr;gap:2.4rem}
  .f91 .footer-cols--map{grid-template-columns:repeat(2,minmax(0,1fr));gap:1.8rem 1.4rem}
}
@media (max-width:599px){
  .f91 .footer-cols--map{grid-template-columns:1fr}
}

/* ---------- 91.6 responsive header + overlay ---------- */
@media (max-width:899px){
  .f91 .hdr-meta{display:none}
  .f91 .hdr-in{gap:.6rem}
  .f91 .hdr-ctl{gap:.25rem}
  .f91 .hdr-btn--solid{padding:.5rem .7rem}
  .f91 .hdr-lang{padding:.45rem .45rem}
  .f91 .hdr-btn{padding:.5rem .5rem}
}
@media (max-width:599px){
  .f91 .hdr-brand-txt{font-size:1rem}
  .f91 .hdr-brand svg{width:2rem;height:2rem}
  /* Search quitte le header (Ctrl+K + overlay quick links restent) */
  .f91 .hdr-btn[data-search-open]{display:none}
  .f91 .nav-ov-grid{
    grid-template-columns:1fr;gap:2rem;
    padding-top:1.4rem;
  }
  .f91 .nav-ov-proof,.f91 .nav-ov-quick{display:none}   /* l'essentiel d'abord : la nav */
  .f91 .nav-ov-t{font-size:1.35rem}
  .f91 .nav-ov-a{padding:.78rem .1rem}
  .f91 .nav-ov-gov-in span{display:none}
  .f91 .advisory-in{gap:.6rem}
  .f91 .advisory-k{display:none}
  .f91 .advisory-t{font-size:var(--fs-xs)}
}
@media (max-width:379px){
  .f91 .hdr-lang{display:none}
}

/* ---------- 91.7 thème clair — conçu, pas inversé ---------- */
[data-theme="light"] .f91 .hdr.is-solid{background:rgba(242,239,233,.88)}
[data-theme="light"] .f91 .hdr::after{background:var(--hairline-l)}
[data-theme="light"] .f91 .hdr-brand{color:var(--ink-1)}
[data-theme="light"] .f91 .hdr-brand:hover .hdr-brand-txt{color:var(--ink-1)}
[data-theme="light"] .f91 .hdr-meta{color:var(--txt-l-2)}
[data-theme="light"] .f91 .hdr-lang{color:var(--txt-l-2)}
[data-theme="light"] .f91 .hdr-lang:hover{color:var(--ink-1);background:rgba(12,12,12,.05)}
[data-theme="light"] .f91 .hdr .theme-toggle:hover{background:rgba(12,12,12,.05)}
[data-theme="light"] .f91 .hdr-btn{color:var(--txt-l-2)}
[data-theme="light"] .f91 .hdr-btn:hover{color:var(--ink-1);background:rgba(12,12,12,.05)}
[data-theme="light"] .f91 .hdr-btn--solid{color:var(--ink-1);background:rgba(12,12,12,.06);border-color:var(--hairline-l)}
[data-theme="light"] .f91 .hdr-btn--solid:hover{background:var(--ink-1);border-color:var(--ink-1);color:var(--paper)}
[data-theme="light"] .f91 .hdr-btn--menu{color:var(--ink-1)}
/* home light : le header flotte sur la vidéo sombre → ivoire */
[data-theme="light"] .home-hero.f91 .hdr-brand,
[data-theme="light"] .home-hero.f91 .hdr-btn--menu{color:var(--ink-1)}
[data-theme="light"] .home-hero.f91 .hdr-lang,
[data-theme="light"] .home-hero.f91 .hdr-btn{color:var(--txt-d-2)}
[data-theme="light"] .home-hero.f91 .hdr-lang:hover,
[data-theme="light"] .home-hero.f91 .hdr-btn:hover{color:var(--txt-d);background:rgba(var(--ivory-rgb),.09)}
[data-theme="light"] .home-hero.f91 .hdr .theme-toggle:hover{background:rgba(var(--ivory-rgb),.09)}
[data-theme="light"] .home-hero.f91 .hdr-meta{color:var(--txt-d-3)}
/* pages internes light : page-hero papier → encre */
[data-theme="light"] .f91:not(.home-hero) .page-hero~.hdr,
[data-theme="light"] .f91:not(.home-hero) .hdr{color:var(--ink-1)}
[data-theme="light"] .f91 .advisory{background:var(--paper-2);border-color:var(--hairline-l)}
/* acide = signal réservé au sombre. Sur papier, l'acide pâle est illisible
   (VLM f91 light) : variante olive foncée pour tout l'acide-TEXTE en light. */
[data-theme="light"] .f91 .advisory-k,
[data-theme="light"] .f91 .advisory-a,
[data-theme="light"] .f91 .advisory-t a:hover{color:#3d3a1a}
[data-theme="light"] .f91 .hdr-btn--solid{border-color:var(--line-2)}
/* défaut préexistant remonté par la boucle VLM : le ↘ acide du pager
   hero disparaissait sur le page-hero papier en light. */
[data-theme="light"] .hero-anchor-a{color:#3d3a1a}
[data-theme="light"] .f91 .nav-ov-proof-cta--scan,
.f91 .nav-ov-proof-cta--scan{color:var(--acid);border-color:var(--acid)}
[data-theme="light"] .f91 .advisory-t a{color:var(--txt-l)}
[data-theme="light"] .f91 .advisory-t a:hover{color:var(--txt-l)}
[data-theme="light"] .f91 .advisory-x{color:var(--txt-l-2)}
[data-theme="light"] .f91 .nav-ov{background:var(--surface-0)}
[data-theme="light"] .f91 .nav-ov-bar,
[data-theme="light"] .f91 .nav-ov-it,
[data-theme="light"] .f91 .nav-ov-gov{border-color:var(--hairline-l)}
[data-theme="light"] .f91 .nav-ov-brand,
[data-theme="light"] .f91 .nav-ov-a{color:var(--ink-1)}
[data-theme="light"] .f91 .nav-ov-a:hover{color:var(--acid)}
[data-theme="light"] .f91 .nav-ov-proof-box{background:var(--paper-2);border-color:var(--hairline-l)}
[data-theme="light"] .f91 .nav-ov-close{color:var(--txt-l-2)}
[data-theme="light"] .f91 .nav-ov-close:hover{color:var(--ink-1);background:rgba(12,12,12,.05)}
[data-theme="light"] .f91 .nav-ov-close span{color:var(--ink-1)}

/* ---------- 91.8 focus visible (WCAG 2.2 AA sur les nouveaux contrôles) ---------- */
.f91 .hdr a:focus-visible,.f91 .hdr button:focus-visible,
.f91 .advisory a:focus-visible,.f91 .advisory button:focus-visible,
.f91 .nav-ov a:focus-visible,.f91 .nav-ov button:focus-visible{
  outline:2px solid var(--focus-ring);outline-offset:var(--focus-offset);border-radius:var(--r-sm);
}

/* ---------- 91.10 héros home — un seul axe, la paire CTA cohérente ------
   VLM final (8.5/10) : « Palantir never mixes alignment axes within one
   block. Pick one (left-aligned stack would match the header). » La
   cascade v23 (SCR-004) est désarmorcée : les trois lignes partagent
   l'axe gauche du header ; la flèche acide reste le seul accent. */
/* v23 centre le bloc héros (text-align:center + align-items:center) :
   f91 le replace sur l'axe GAUCHE du header — un seul système
   d'alignement par bloc (VLM : « left-aligned stack would match the
   header »). */
.f91 .hero-home{text-align:left}
.f91 .hero-home .hero-copy{align-items:flex-start}
.f91 .hero-home .hero-copy>h1{align-items:flex-start}
.f91 .hero-home .hl{justify-content:flex-start}
.f91 .hero-home .hero-sub{align-items:flex-start}
.f91 .hero-home .hero-cta{justify-content:flex-start}
.f91 .hero-home h1 .hl:nth-child(1),
.f91 .hero-home h1 .hl:nth-child(3){margin-left:0}
/* la paire CTA : deux rectangles de la MÊME famille — la construction
   à cellule divisée (v23) est remplacée sur le héros par la paire
   classique pleine largeur : solide acide / contour, flèche PLATE
   currentColor pour les deux (mask), hover : la flèche part ↗. */
.f91 .hero-home .hero-cta .btn::after{
  content:"";flex:none;width:.95rem;height:.95rem;
  margin-left:.6em;align-self:center;
  background:currentColor;
  border:0;border-radius:0;
  -webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7l10 10M17 9v8H9'/%3E%3C/svg%3E") center/contain no-repeat;
  mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7 7l10 10M17 9v8H9'/%3E%3C/svg%3E") center/contain no-repeat;
  transition:transform var(--dur-fast) var(--ease-out);
}
.f91 .hero-home .hero-cta .btn:hover::after{transform:translate(2px,-2px)}
.f91 .hero-home .hero-cta .btn-outline::after{background:currentColor}
.f91 .hero-home .hero-cta .btn-outline:hover::after{background:currentColor}
/* défaut light PRÉEXISTANT remonté par la boucle : sur le héros home
   (vidéo sombre dans les deux thèmes), le remap light rendait le texte
   acide IVOIRE (illisibilité 2:1 sur lime) et le texte outline ENCRE
   (invisible sur la vidéo). Le héros home est sombre par construction —
   ses boutons gardent les encres sombres. */
.f91 .hero-home .hero-cta .btn-acid{color:#141311}
.f91 .hero-home .hero-cta .btn-acid:hover{color:#141311}
[data-theme="light"] .f91 .hero-home .hero-cta .btn-outline{color:#f3f1ec}
[data-theme="light"] .f91 .hero-home .hero-cta .btn-outline:hover{color:#f3f1ec}

/* défaut remonté par la boucle VLM : le bouton du terminal portait DEUX
   flèches (le ↗ inline du design v26 + la cellule ::after de la
   signature v23) — la cellule se retire dans le terminal, le ↗ inline
   reste (registre mono du panneau). */
.f91 .hero-art .btn::after{display:none}

/* ---------- 91.9 print : le chrome se retire ---------- */
@media print{
  .f91 .hdr,.f91 .advisory,.f91 .nav-ov,.f91 .mobile-actionbar,.f91 .to-top{display:none!important}
}
"""
