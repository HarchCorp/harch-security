# -*- coding: utf-8 -*-
"""Harch Security v2 — stylesheet. 16/8/4 geometry, charcoal/ivory/gold, cinematic understatement."""

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--font-ui);color:var(--ink);background:var(--ivory);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
img,svg{display:block;max-width:100%}
a{color:inherit}
::selection{background:var(--gold);color:var(--charcoal)}
:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.skip{position:absolute;left:-9999px;top:0;background:var(--gold);color:var(--charcoal);padding:var(--s2) var(--s4);z-index:200}
.skip:focus{left:var(--s2);top:var(--s2)}

.wrap{max-width:1440px;margin:0 auto;padding-left:var(--s4);padding-right:var(--s4)}
.wrap-c{max-width:960px;margin:0 auto;padding-left:var(--s4);padding-right:var(--s4)}
.wrap-w{max-width:1152px;margin:0 auto;padding-left:var(--s4);padding-right:var(--s4)}
@media(max-width:640px){.wrap,.wrap-c,.wrap-w{padding-left:var(--s3);padding-right:var(--s3)}}

/* ---------------------------------------------------------------- header */
.hd{position:sticky;top:0;z-index:100;background:rgba(16,17,20,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line-dark)}
.hd-i{display:flex;align-items:center;gap:var(--s6);height:64px}
.logo{display:flex;align-items:center;gap:var(--s2);text-decoration:none;color:var(--ivory);letter-spacing:.18em;font-size:13px;font-weight:600;white-space:nowrap}
.logo .mark{width:22px;height:22px;flex:none}
.hd nav.main{display:flex;align-items:center;gap:var(--s1);flex:1;justify-content:center}
.hd nav.main>div{position:relative}
.hd nav.main a.top,.hd nav.main button.top{background:none;border:0;color:var(--ivory);opacity:.85;font:inherit;font-size:14px;padding:var(--s2) var(--s3);cursor:pointer;text-decoration:none;letter-spacing:.02em;border-radius:var(--r)}
.hd nav.main a.top:hover,.hd nav.main button.top:hover,.hd nav.main button.top[aria-expanded="true"],.hd nav.main a.top[aria-current="page"]{opacity:1;color:var(--gold)}
.hd-act{display:flex;align-items:center;gap:var(--s2);margin-left:auto}
.hd-act .ic{color:var(--ivory);opacity:.8;text-decoration:none;font-size:14px;padding:var(--s2);display:inline-flex;align-items:center;gap:6px}
.hd-act .ic:hover{opacity:1;color:var(--gold)}
.langs{display:flex;gap:var(--s1);font-size:13px}
.langs a{color:var(--ivory);opacity:.55;text-decoration:none;padding:var(--s1) var(--s2)}
.langs a:hover{opacity:.9}
.langs a.on{opacity:1;color:var(--gold);border-bottom:1px solid var(--gold)}
.btn{display:inline-flex;align-items:center;gap:var(--s2);padding:var(--s2) var(--s4);border-radius:var(--r);font-size:14px;font-weight:600;text-decoration:none;letter-spacing:.02em;cursor:pointer;border:1px solid transparent;transition:transform .15s ease,box-shadow .15s ease}
.btn-gold{background:var(--gold);color:#14150f}
.btn-gold:hover{background:var(--gold-deep);transform:translateY(-1px)}
.btn-ghost{border-color:rgba(244,241,233,.4);color:var(--ivory)}
.btn-ghost:hover{border-color:var(--gold);color:var(--gold)}
.hd .btn-gold{padding:var(--s2) var(--s3)}
.burger{display:none;background:none;border:0;color:var(--ivory);font-size:14px;padding:var(--s2);cursor:pointer;letter-spacing:.08em}

/* mega panel */
.panel{position:absolute;top:100%;left:-24px;min-width:640px;background:var(--ivory);border:1px solid var(--line);border-top:2px solid var(--gold);box-shadow:0 var(--s6) var(--s8) rgba(16,17,20,.18);display:none;padding:var(--s6) var(--s6) var(--s4);z-index:120;border-radius:0 0 var(--r) var(--r)}
.hd nav.main>div:hover .panel,.hd nav.main>div:focus-within .panel,.hd nav.main>div.open .panel{display:block}
.panel .cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:var(--s6)}
.panel h5{margin:0 0 var(--s3);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.panel a{display:block;padding:var(--s2) 0;text-decoration:none;color:var(--ink);font-size:14px;line-height:1.35}
.panel a b{display:block;font-weight:600}
.panel a span{display:block;color:var(--muted);font-size:12.5px;margin-top:2px}
.panel a:hover b{color:var(--gold-deep)}
.panel .all{margin:var(--s4) 0 0;border-top:1px solid var(--line);padding-top:var(--s3)}
.panel .all a{font-size:13px;font-weight:600;color:var(--gold-deep);padding:0}

/* breadcrumbs */
.crumbs{padding:var(--s6) 0 0;font-size:13px;color:var(--muted)}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:var(--s2);margin:0;padding:0}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--gold-deep)}
.crumbs li+li::before{content:"/";margin-right:var(--s2);color:var(--line)}

/* hero */
.hero{background:linear-gradient(160deg,#101114 0%,#14161a 55%,#17181d 100%);color:var(--ivory);padding:var(--s16) 0;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;inset:0;background:radial-gradient(640px 340px at 82% 8%,rgba(198,161,91,.14),transparent 70%);pointer-events:none}
.hero .eyebrow{font-size:11.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin:0 0 var(--s4)}
.hero h1{font-family:var(--font-display);font-weight:400;font-size:clamp(2.1rem,4.6vw,3.6rem);line-height:1.12;margin:0 0 var(--s4);max-width:18ch;letter-spacing:.005em}
.hero .lede{font-size:clamp(1rem,1.4vw,1.2rem);color:rgba(244,241,233,.78);max-width:56ch;margin:0 0 var(--s8)}
.hero .acts{display:flex;gap:var(--s3);flex-wrap:wrap}
.hero .badge{display:inline-flex;align-items:center;gap:var(--s2);margin-bottom:var(--s4)}
.hero .dim{color:rgba(244,241,233,.55);font-size:14px;margin-top:var(--s6)}

/* status badge */
.st{display:inline-flex;align-items:center;gap:8px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:6px 14px;border-radius:999px;border:1px solid}
.st i{width:8px;height:8px;border-radius:50%;display:inline-block}
.st.avail{color:var(--gold-deep);border-color:rgba(169,130,47,.45)}
.st.avail i{background:var(--gold)}
.st.dev{color:#4c637a;border-color:rgba(125,147,168,.5)}
.st.dev i{background:var(--steel)}
.st.road{color:var(--muted);border-color:rgba(111,106,92,.4)}
.st.road i{background:var(--muted)}

/* sections */
section{padding:var(--s12) 0}
.sec-light{background:var(--ivory)}
.sec-paper{background:var(--paper)}
.sec-dark{background:var(--charcoal);color:var(--ivory)}
.sec-dark h2,.sec-dark h3{color:var(--ivory)}
.sec-dark .sub{color:rgba(244,241,233,.66)}
h2{font-family:var(--font-display);font-weight:400;font-size:clamp(1.6rem,2.6vw,2.2rem);line-height:1.2;margin:0 0 var(--s4);letter-spacing:.005em}
h3{font-size:1.05rem;font-weight:600;margin:0 0 var(--s2)}
.sub{color:var(--muted);font-size:16px;max-width:60ch;margin:0 0 var(--s8)}
.sec-dark .sub{color:rgba(244,241,233,.66)}
.kicker{font-size:11.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold-deep);margin:0 0 var(--s2)}
.sec-dark .kicker{color:var(--gold)}

/* grids + cards */
.grid{display:grid;gap:var(--s3)}
.g3{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.g2{grid-template-columns:repeat(auto-fill,minmax(380px,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:var(--s6);text-decoration:none;display:flex;flex-direction:column;gap:var(--s2);transition:border-color .15s ease,transform .15s ease;box-shadow:0 1px 0 rgba(20,21,15,.03)}
.sec-dark .card{background:var(--panel);border-color:var(--line-dark)}
.card:hover{border-color:var(--gold);transform:translateY(-2px)}
.card .t{font-weight:600;font-size:16px}
.card .d{color:var(--muted);font-size:14px;line-height:1.5}
.sec-dark .card .d{color:rgba(244,241,233,.6)}
.card .go{color:var(--gold-deep);font-size:13px;font-weight:600;margin-top:auto}
.sec-dark .card .go{color:var(--gold)}
.card .st{margin-bottom:var(--s2)}
.card .st.align{margin-bottom:var(--s2)}

/* list block */
.cov{display:grid;grid-template-columns:1fr 1fr;gap:var(--s2) var(--s6);padding:0;margin:var(--s4) 0;list-style:none}
.cov li{padding:var(--s2) 0 var(--s2) var(--s4);position:relative;color:var(--ink)}
.sec-dark .cov li{color:rgba(244,241,233,.85)}
.cov li::before{content:"";position:absolute;left:0;top:14px;width:8px;height:1.5px;background:var(--gold)}
@media(max-width:640px){.cov{grid-template-columns:1fr}}

/* article */
.art h1{font-family:var(--font-display);font-weight:400;font-size:clamp(1.9rem,3.6vw,2.8rem);line-height:1.15;margin:0 0 var(--s3)}
.art .meta{font-size:13px;color:var(--muted);letter-spacing:.04em;margin:0 0 var(--s8)}
.art .lede{font-size:20px;line-height:1.5;color:#3d3a2f;margin:0 0 var(--s8)}
.art p{margin:0 0 var(--s4);max-width:68ch}
.art p:last-child{margin-bottom:0}

/* faq */
.faq{border-top:1px solid var(--line)}
.sec-dark .faq{border-color:var(--line-dark)}
.faq details{border-bottom:1px solid var(--line)}
.sec-dark .faq details{border-color:var(--line-dark)}
.faq summary{cursor:pointer;list-style:none;padding:var(--s4) 0;font-weight:600;font-size:15.5px;display:flex;justify-content:space-between;gap:var(--s4)}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--gold-deep);font-weight:400;flex:none}
.faq details[open] summary::after{content:"–"}
.faq .a{padding:0 0 var(--s4);color:var(--muted);max-width:66ch}
.sec-dark .faq .a{color:rgba(244,241,233,.66)}

/* pricing */
.tier{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:var(--s6);display:flex;flex-direction:column;gap:var(--s3)}
.tier h3{font-family:var(--font-display);font-weight:400;font-size:1.35rem;margin:0}
.tier .price-note{font-size:13px;color:var(--muted)}
.tier .what{margin:var(--s2) 0 0;padding:0 0 0 var(--s4);list-style:none}
.tier .what li{padding:var(--s1) 0;position:relative;font-size:14px}
.tier .what li::before{content:"";position:absolute;left:-16px;top:12px;width:8px;height:1.5px;background:var(--gold)}

/* cta band */
.cta{background:linear-gradient(140deg,#101114,#1d1f26);color:var(--ivory);padding:var(--s12) 0}
.cta h2{margin-bottom:var(--s3)}
.cta p{color:rgba(244,241,233,.7);max-width:52ch;margin:0 0 var(--s6)}
.cta .acts{display:flex;gap:var(--s3);flex-wrap:wrap}

/* footer */
.ft{background:#0c0d0f;color:rgba(244,241,233,.72);padding:var(--s12) 0 var(--s6);border-top:2px solid var(--gold)}
.ft-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:var(--s6);margin-bottom:var(--s12)}
@media(max-width:1100px){.ft-grid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:640px){.ft-grid{grid-template-columns:1fr 1fr}}
.ft h5{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin:0 0 var(--s3)}
.ft ul{list-style:none;margin:0;padding:0}
.ft li{margin:0 0 var(--s1)}
.ft a{color:rgba(244,241,233,.72);text-decoration:none;font-size:13.5px}
.ft a:hover{color:var(--gold)}
.ft .brand{max-width:280px}
.ft .brand .logo{margin-bottom:var(--s3)}
.ft .brand p{font-size:13px;color:rgba(244,241,233,.5)}
.ft-bot{border-top:1px solid var(--line-dark);padding-top:var(--s4);display:flex;justify-content:space-between;gap:var(--s4);flex-wrap:wrap;font-size:12.5px;color:rgba(244,241,233,.45)}
.ft-bot a{color:rgba(244,241,233,.45)}

/* search */
.srch input{width:100%;font:inherit;font-size:17px;padding:var(--s4);border:1px solid var(--line);border-radius:var(--r);background:#fff}
.srch input:focus{border-color:var(--gold);outline:none}
.srch .hint{color:var(--muted);font-size:13px;margin:var(--s2) 0 var(--s6)}
.srch .res{margin:0;padding:0;list-style:none}
.srch .res li{border-bottom:1px solid var(--line)}
.srch .res a{display:block;padding:var(--s4) 0;text-decoration:none}
.srch .res b{display:block;font-size:16px}
.srch .res span{display:block;color:var(--muted);font-size:13.5px;margin-top:2px}
.srch .res a:hover b{color:var(--gold-deep)}

/* reveal animation */
.rv{opacity:0;transform:translateY(14px);transition:opacity .5s ease,transform .5s ease}
.rv.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}}

/* mobile nav */
@media(max-width:1180px){
  .hd nav.main{display:none}
  .burger{display:block;order:3;margin-left:auto}
  .hd-act{margin-left:0}
  .hd .btn-gold{display:none}
  .mob{position:fixed;inset:64px 0 0;background:var(--charcoal);z-index:110;overflow-y:auto;padding:var(--s4) var(--s4) var(--s12);display:none}
  .mob.open{display:block}
  .mob details{border-bottom:1px solid var(--line-dark)}
  .mob summary{color:var(--ivory);font-size:16px;padding:var(--s4) 0;cursor:pointer;list-style:none;display:flex;justify-content:space-between}
  .mob summary::after{content:"+";color:var(--gold)}
  .mob details[open] summary::after{content:"–"}
  .mob .mlist{padding:0 0 var(--s4)}
  .mob .mlist a{display:block;color:rgba(244,241,233,.8);text-decoration:none;font-size:14.5px;padding:var(--s2) 0}
  .mob .mlist a:hover{color:var(--gold)}
  .mob .mlist h6{font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);margin:var(--s4) 0 var(--s1)}
}
@media(min-width:1181px){.mob{display:none}}
"""
