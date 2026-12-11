#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 104 — CSS : les règles des 9 captures sur le système papier.

S'ajoute à main.css (section dédiée « 104 ») :
  - hero--cin : plein écran, vidéo fond absolu, titre clair, scrim,
    scroll cue circulaire bas-centre, pause bas-droite (capture 1)
  - hero-rest : l'écran 2 du hero (terminal + widget) sur papier
  - chips rail sig-tags : chips inversées sombres (capture 2)
  - banded rows : rangées produits pleine largeur alternées, nom géant
    droite, filigrane (captures 4/5/6)
  - méga-menu sombre : overlay encre, connectors elbow (capture 9)
Idempotent : la section est remplacée si elle existe déjà.
"""

import io, os

CSS = "/home/z/my-project/site/src/harch/assets/css/main.css"
MARK = "/* ===== 104 (chantier) — copies des 9 captures ===== */"

BLOCK = MARK + r"""
/* --------------------------------------------------------------------------
   A. CAPTURE 1 — hero home plein écran : vidéo fond, titre clair centré,
   scroll cue, pause. La capture : un écran, pas une section.
   -------------------------------------------------------------------------- */
.hero--cin{
  min-height:100svh;
  display:flex;align-items:center;
  padding-top:calc(4.25rem + var(--adv-h,2.6rem));
  background:var(--ink-1);
}
.hero--cin .hero-media{position:absolute;inset:0;display:block;z-index:0;
  background:var(--ink-1)}
.hero--cin .ambient-video,.hero--cin video{
  position:absolute;inset:0;width:100%;height:100%;
  object-fit:cover;display:block}
.hero-scrim{
  position:absolute;inset:0;z-index:1;
  background:linear-gradient(180deg,
    rgba(20,19,17,.42) 0%,rgba(20,19,17,.18) 42%,rgba(20,19,17,.62) 100%);
}
.hero-cin-in{position:relative;z-index:2;width:100%}
.hero-copy--cin{max-width:64rem;color:var(--paper)}
/* capture 1 : headline light-weight, blanc, sentence-style — le rotor
   chantier 93 garde son mécanisme, l'habit passe au clair */
.hero--cin h1,.hero--cin .t-hero{
  color:var(--paper);font-weight:500;
  letter-spacing:-.02em;line-height:.98;
}
.hero--cin .hl{color:var(--paper)}
.hero--cin .caret{background:var(--paper)}
.hero--cin .hl-arrow{color:var(--paper)}
.hero--cin .hero-sub--subhero{color:rgba(246,244,239,.82)}
.hero--cin .hero-proof{color:rgba(246,244,239,.72)}
.hero--cin .hero-proof li+li::before{color:rgba(246,244,239,.5)}
/* CTA : le primaire acide reste LA conversion ; le secondaire passe
   outline clair (papier) — capture 1 : chrome discret sur média */
.hero--cin .btn-outline{border-color:rgba(246,244,239,.55);color:var(--paper)}
.hero--cin .btn-outline:hover{border-color:var(--paper);background:rgba(246,244,239,.08)}
/* scroll cue : cercle hairline clair, bas-centre (capture 1) */
.hero-scroll{
  position:absolute;left:50%;transform:translateX(-50%);
  bottom:1.4rem;z-index:3;width:2.7rem;height:2.7rem;
  display:flex;align-items:center;justify-content:center;
  border:1px solid rgba(246,244,239,.5);border-radius:var(--r-full);
  color:var(--paper);text-decoration:none;
  transition:border-color var(--dur-fast) var(--ease-out),
             color var(--dur-fast) var(--ease-out)}
.hero-scroll:hover{border-color:var(--paper)}
.hero-scroll-ico{width:1.1rem;height:1.1rem;display:block}
.hero-scroll-ico svg{width:100%;height:100%;display:block;
  animation:heroScroll 2.2s var(--ease-in-out) infinite}
@keyframes heroScroll{0%,100%{transform:translateY(0)}50%{transform:translateY(.18rem)}}
/* pause : bouton fantôme circulaire bas-droite (capture 1) */
.hero-pause{
  position:absolute;right:1.4rem;bottom:1.4rem;z-index:3;
  width:2.7rem;height:2.7rem;border-radius:var(--r-full);
  display:flex;align-items:center;justify-content:center;
  background:rgba(20,19,17,.35);border:1px solid rgba(246,244,239,.4);
  color:var(--paper);cursor:pointer;
  transition:background var(--dur-fast) var(--ease-out)}
.hero-pause:hover{background:rgba(20,19,17,.6)}
.hero-pause svg{width:1.05rem;height:1.05rem;display:block}
.hero-pause[aria-pressed="true"] svg{opacity:.9}
/* reduced-motion : la vidéo reste sur son poster, le cue n'anime plus */
@media (prefers-reduced-motion:reduce){
  .hero--cin video{animation:none}
  .hero-scroll-ico svg{animation:none}
}
/* l'écran 2 : le terminal sur papier — même discipline que le reste */
.hero-rest{position:relative;background:var(--paper);padding-block:clamp(2.2rem,5vw,4rem) clamp(1.8rem,4vw,3rem);border-bottom:1px solid var(--hairline)}
.hero-rest-in{display:grid;gap:2rem}
.hero-copy--rest{max-width:64rem}

/* --------------------------------------------------------------------------
   B. CAPTURE 2 — chips rail : chips nommées produit, état sélectionné
   INVERSÉ sombre (le référent inverse la chip active), SEE ALL à droite.
   -------------------------------------------------------------------------- */
.sig-tag{
  font-family:var(--mono);font-size:var(--fs-2xs);font-weight:500;
  letter-spacing:.08em;text-transform:uppercase;
  color:var(--ink-2);background:var(--paper-2);
  border:1px solid var(--hairline);border-radius:var(--r-full);
  padding:.55rem 1rem;cursor:pointer;white-space:nowrap;
  transition:all var(--dur-fast) var(--ease-out)}
.sig-tag:hover{border-color:var(--ink-3)}
.sig-tag.is-on{
  color:var(--paper);background:var(--ink-1);border-color:var(--ink-1)}
.sig-see{
  font-family:var(--mono);font-size:var(--fs-2xs);font-weight:500;
  letter-spacing:.1em;text-transform:uppercase;color:var(--ink-1);
  text-decoration:none;border-bottom:1px solid var(--ink-3);
  padding-bottom:.14rem;white-space:nowrap}
.sig-see:hover{border-color:var(--ink-1)}
.sig-tags{gap:.55rem}

/* --------------------------------------------------------------------------
   C. CAPTURES 4/5/6 — rangées bandées : chaque produit est une bande
   pleine largeur, texte court à gauche, NOM GÉANT à droite, alternance
   papier/papier-2, filigrane mono derrière, filet haut.
   -------------------------------------------------------------------------- */
.pband{border-top:1px solid var(--hairline);padding-block:clamp(1.6rem,3.5vw,3rem);
  position:relative;overflow:hidden}
.pband:nth-child(even){background:var(--paper-2)}
.pband-a{display:grid;grid-template-columns:minmax(0,34rem) minmax(0,1fr);
  gap:2rem 6vw;align-items:start}
.pband-txt{max-width:34rem;color:var(--ink-2);font-size:var(--fs-sm);
  line-height:1.55;padding-top:.8rem}
.pband-txt .eyebrow{margin-bottom:.6rem}
.pband-name{
  font-family:var(--display);font-weight:500;line-height:.96;
  letter-spacing:-.02em;color:var(--ink-1);
  font-size:clamp(2.6rem,7vw,9rem);
  display:block;text-decoration:none}
.pband-name:hover{color:var(--ink-2)}
.pband-name .pband-n{font-size:.36em;vertical-align:.62em;
  font-family:var(--mono);font-weight:500;color:var(--ink-3);
  letter-spacing:.06em;margin-left:1.6rem;white-space:nowrap}
.pband-what{margin:.5rem 0 0;font-size:var(--fs-sm);color:var(--ink-2);
  max-width:30rem}
/* filigrane : grand glyphe mono très pâle derrière le nom (capture 4/5) */
.pband-mark{
  position:absolute;right:var(--gutter);bottom:-1.2rem;
  font-family:var(--mono);font-weight:500;
  font-size:clamp(8rem,18vw,16rem);line-height:1;
  color:var(--ink-1);opacity:.04;pointer-events:none;user-select:none}
@media (max-width:1049.98px){
  .pband-a{grid-template-columns:1fr;gap:1.1rem}
  .pband-name{font-size:clamp(2.2rem,9vw,4rem)}
  .pband-mark{display:none}
}

/* --------------------------------------------------------------------------
   E. CAPTURE 9 — méga-menu sombre : l'overlay passe sur encre, texte
   papier, connectors elbow (⌐) des sous-liens, colonnes par filets.
   -------------------------------------------------------------------------- */
.nav-ov--104{background:var(--ink-1);color:var(--paper)}
.nav-ov--104 .nav-ov-bar{border-bottom:1px solid rgba(246,244,239,.16)}
.nav-ov--104 .nav-ov-brand{color:var(--paper)}
.nav-ov--104 .nav-ov-brand-t em{color:rgba(246,244,239,.66)}
.nav-ov--104 .nav-ov-close{color:rgba(246,244,239,.8)}
.nav-ov--104 .nav-ov-close:hover{color:var(--paper);background:rgba(246,244,239,.08)}
.nav-ov--104 .nav-ov-close span{color:var(--paper)}
.nav-ov--104 .nav-ov-k{color:rgba(246,244,239,.6)}
.nav-ov--104 .nav-ov-k::before{background:var(--acid)}
.nav-ov--104 .nav-ov-it{border-bottom:1px solid rgba(246,244,239,.14)}
.nav-ov--104 .nav-ov-a{color:var(--paper)}
.nav-ov--104 .nav-ov-a:hover{color:rgba(246,244,239,.75)}
.nav-ov--104 .nav-ov-t{color:var(--paper)}
.nav-ov--104 .nav-ov-n{color:rgba(246,244,239,.45)}
.nav-ov--104 .nav-ov-sub a{color:rgba(246,244,239,.72)}
.nav-ov--104 .nav-ov-sub a:hover{color:var(--paper)}
.nav-ov--104 .nav-ov-sub a .n{color:rgba(246,244,239,.45)}
/* connectors elbow : le préfixe ⌐ du référent remplace ↳ */
.nav-ov-sub a .n{content:"⌐"}
/* offres/notes : liens soulignés du référent (texte, pas boutons) */
.nav-ov--104 .nav-ov-ql a{color:rgba(246,244,239,.8);text-decoration:underline;
  text-decoration-color:rgba(246,244,239,.3);text-underline-offset:.22em}
.nav-ov--104 .nav-ov-ql a:hover{color:var(--paper)}
.nav-ov--104 .nav-ov-gov{border-top:1px solid rgba(246,244,239,.14)}
.nav-ov--104 .nav-ov-gov-in span{color:rgba(246,244,239,.55)}
.nav-ov--104 .nav-ov-gov-in a{color:rgba(246,244,239,.55)}
.nav-ov--104 .nav-ov-gov-in a:hover{color:var(--paper)}
.nav-ov--104 .nav-ov-proof-box{background:rgba(246,244,239,.05);
  border:1px solid rgba(246,244,239,.14)}
.nav-ov--104 .nav-ov-proof-n b{color:var(--paper)}
.nav-ov--104 .nav-ov-proof-n span{color:rgba(246,244,239,.6)}
.nav-ov--104 .nav-ov-proof-src{color:rgba(246,244,239,.5)}
.nav-ov--104 .nav-ov-proof-cta{color:var(--paper)}
.nav-ov--104 .nav-ov-proof-cta--scan{color:var(--acid)}

@media (max-width:1049.98px){
  .hero--cin h1{font-size:clamp(2.4rem,11vw,3.4rem)}
  .hero-scroll{width:2.3rem;height:2.3rem;bottom:1rem}
  .hero-pause{width:2.3rem;height:2.3rem;right:1rem;bottom:1rem}
  .hero-scroll{display:none}
}
"""

s = io.open(CSS, encoding="utf-8").read()
if MARK in s:
    # remplace la section entière (jusqu'au prochain commentaire de section)
    import re
    s = re.sub(re.escape(MARK) + r".*?(?=\n/\* ===== |\Z)", MARK + BLOCK, s, flags=re.S)
    print("[ok] section 104 remplacée")
else:
    s = s.rstrip("\n") + "\n\n" + BLOCK
    io.open(CSS, "w", encoding="utf-8").write(s)
    print("[ok] section 104 ajoutée")
io.open(CSS, "w", encoding="utf-8").write(s)
