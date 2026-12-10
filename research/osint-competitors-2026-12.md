# Harch Security — Competitive OSINT Dossier v3 (DEEPENED · tri-source)
**Date:** 2026-12-01 (v3) · **Owner:** HarchCorp/harch-security · **Purpose:** maximize win rate (site + pitch)
**v3 changes (3 parallel research tracks, public sources only):**
- **Corrections:** Dataprotect Abidjan subsidiary opened **Feb 2023** (not Nov 2026); Orange MicroSoc Morocco "26 Nov 2026 relaunch" **UNVERIFIED** (original launch Sep 2021); DGSSI chief spelled **Boutrig**, appointed by royal decree **1 Sep 2025**.
- **New:** CNSS-breach reputational baggage on Azzouzi (Le Desk, Apr 2025); Orange "Trust the Future" strategy launched from Casablanca; Afterworks B2B + Coaxis documentary screening (12 Nov 2026); ECOWAS Women in Cybersecurity Week Rabat (16–20 Nov 2026); CyberOne.ma as the only visible MSSP rival; the invisible-competitor set; Cybastion × Cisco Abidjan centre (5 Nov 2026); BCEAO/COBAC compliance hooks; CrowdStrike acquiring Zscaler (~$43.9B, 23 Nov 2026); global "agentic" language refresh; DGSSI attack stats (+42% 2023→2024, 20.7M attempts detected 2025).
**Sources:** open web — press (Telquel, La Vie Éco, Le Desk, LesEco, Le Matin, Aujourd'hui le Maroc, Maroc24, North Africa Post, itweb.africa, helpnetsecurity, prnewswire), company sites, LinkedIn public pages, event programs, regulator sites. Public information only; unverifiable items marked UNVERIFIED.

---

## 1. The battlefield (market numbers, cross-checked)

| Metric | Value | Source |
|---|---|---|
| Morocco cybersecurity market 2026 | USD 157.11M → 238.12M by 2031 (CAGR 8.67%) | Mordor Intelligence |
| Morocco MDR/SOC segment | USD 168M (2026) → 360M (2031), CAGR 13.5% | KenResearch |
| Morocco MSSP/SOC segment | USD 68M (2025) → 165M (2032), CAGR 13.5% | KenResearch |
| Named market leaders (MDR/SOC) | **Dataprotect, Orange Cyberdefense Maroc, Eviden Morocco, Thales Morocco, IBM Morocco** | KenResearch |
| Managed security services | fastest-growing offering, 15.23% CAGR | Mordor |
| Cloud deployments | fastest CAGR 17.42% | Mordor |
| SME segment | 15.67% CAGR (fastest org size) | Mordor |
| BFSI | 25.10% revenue share (largest vertical) | Mordor |
| Healthcare | fastest vertical, 16.74% CAGR | Mordor |
| **Attacks in Morocco +42% (2023→2024); 20.7M attempts detected in 2025** | DGSSI figures, relayed in market content | rmgsolutions.ma citing DGSSI |
| Cyber maturity index | 56% in 2026 vs 49% in 2025 | Adyson |
| Skills shortage | **84% of surveyed Moroccan orgs face cyber skills shortage** (Jul 2026) | Munidos relay |
| One SME attack loss | **800,000 DH** cited as a single-SME loss example | rmgsolutions.ma content marketing |

**Reading:** money flows to *managed/MDR/SOC* + *cloud*; the named top-5 are integrators + one local champion (Dataprotect). The 84% skills shortage + the 42% attack growth are the two strongest managed-services pitch numbers in the market.

## 2. Demand catalysts (what puts buyers at the table)

1. **CNSS breach (Apr 2025)** — pushed MFA, endpoint hardening, outsourced 24/7 monitoring onto executive agendas; banks aligned with central-bank guidelines. **Also the market's biggest reputational weapon:** the provider's shield was reported inoperable (see §4.1). (Mordor; Le Desk)
2. **Law 05-20** — binding security, audit, incident-reporting duties; fines to MAD 400,000, doubled for repeats; DGSSI enforces. (nhimg.org)
3. **PASSI qualification (DGSSI)** — recognized-audit-provider gate; buyers verify qualification before engaging. No public PASSI list found at any reachable address — visibility gap Harch can exploit (publish a "how to verify your provider" note). (RMG Solutions guide)
4. **DGSSI cloud rule** — "Très Sensible" government workloads stay onshore; Oracle twin regions (2024) satisfy residency → NGFW/SASE/compliance spend follows. (Mordor, korte-law)
5. **Digital Morocco 2030** — secure digital ID, 240,000 tech jobs → IAM, key management, compliance monitoring. (Mordor)
6. **FIFA 2030 bid + Tanger-Med 5G** — critical-infrastructure hardening; OT security budgets. (Mordor)
7. **CNDP pressure on commercial data reuse (24 Nov 2026)** — "les données personnelles ne peuvent être librement réutilisées à des fins commerciales" → data-governance audits. (LesEco)
8. **Talent shortage (84%)** — strengthens buy-hours-not-headcount. (Munidos/Mordor)

## 3. Per-competitor deep cards — the top-5 set

### 3.1 Dataprotect — the local champion (CLOSEST RIVAL)
- **Base:** Casablanca (2009). **Patron:** **Ali El Azzouzi** (Founder/CEO). **Scale:** ~200 staff, MAD 250M revenue, ~60% export; PFI/PASSI/PCI-QSA/ISO 27001 SOC; Africa's first mobile CyberSOC. (Telquel GITEX profile; wearetech.africa)
- **Fresh moves (2025–2026):** Ministry of Economy SI security engagement **8.5 MDH** (La Vie Éco); **Abidjan subsidiary — opened Feb 2023** (L'Économiste; WeAreTech Africa; operating since 2022 per Telquel — Nov-2026 "opening" claims are an expansion story, current Abidjan activity UNVERIFIED); Dubai presence since May 2024; GITEX Africa 2026 "Who's Who — vigie de la cybersécurité africaine" (Telquel, 24 Mar 2026); cyberdiplomacy ambassadors training at Moroccan Cybersecurity Week.
- **Reputational baggage (use with care, factual):** the CNSS breach — Le Desk: "**le bouclier de Dataprotect était inopérant**" (11 Apr 2025); LesEco "CNSS Leaks" fallout (27 Apr 2025). Dataprotect was CNSS's provider.
- **Attack surface:** consulting-first aura; statesman brand ≠ 24/7 ops proof; international sprawl (Paris 2016, Abidjan, Dubai) splits attention.
- **Counter:** ops proof — response numbers, EN·FR 1:1 estate, 31-capability single doctrine; never attack the CNSS story directly, let published operational transparency speak.

### 3.2 Orange Cyberdefense Maroc — the global MSSP (MOST DANGEROUS)
- **Base:** Casablanca (filial since 2013). **Patrons:** **Emmanuel Cheriet** (Directeur Maghreb & Afrique de l'Ouest); **Alex Boisserie** (DG Maroc — lowest public profile of the watchlist; 2025-26 communication runs under the corporate brand and Nouhade Mechkour, directrice ICT Orange Maroc).
- **Fresh moves (Nov 2026):** 3rd **Afterworks B2B** in Casablanca (12 Nov, ~60 CIOs, screening of Orange documentary *Don't Go to the Police* on the Coaxis attack that hit ~350,000 French firms); telecom partnership of the DGSSI-backed **ECOWAS Women in Cybersecurity Week** (16–20 Nov, Rabat); **"Trust the Future" 2026-2030 strategy launched from Casablanca** (Morocco→Africa/Middle-East digital-leadership frame); **MicroSoc** — XDR for SMEs, claimed relaunched 26 Nov 2026 (**UNVERIFIED** in press; original Morocco launch Sep 2021 — treat as LinkedIn-invitation relaunch).
- **Credentials armor:** IDC MarketScape Leader (2024 European MDR), Forrester Strong Performer, 32 hubs, "hosted in Europe, sovereignty guaranteed."
- **Attack surface:** telecom-group pricing/process weight; FR-heavy content (no true EN·FR estate); "hosted in Europe" cuts both ways vs DGSSI onshore instincts; DG invisible.
- **Counter:** bilingual 1:1 parity, Casablanca HQ + one-business-day response, honest engagement models (our pricing page refuses blind quotes — the anti-try-and-buy pitch, now with the SME lock-in FAQ live).

### 3.3 Eviden (Atos) Morocco — the sovereign integrator
- Casablanca. Institutional face, no local founder story. Sovereign cybersecurity product lines (critical systems, Vision AI); Assises 2026 presence. **Attack surface:** integrator margins, offshore decision centers. **Counter:** local decision speed + founder accountability.

### 3.4 Thales Morocco / IBM Morocco — the enterprise majors
- Critical-infrastructure/crypto heritage (Thales); enterprise AI+security stack (IBM). Credible for BFSI giants, weak in SME/mid-market intimacy. **Counter:** SME + mid-market focus, response-time proof.

### 3.5 MTDS — the legacy institution
- **Rabat (1993, first ISP). Patron: Karl U. Stanzick (Managing Director).** 2026 positioning: **AI-driven threats** — 11 Mar 2026 client/partner session with **Hornetsecurity by Proofpoint** (M365 protection, data compliance); pushes "M365 is not a fortress by default"; 91% of attacks start with email; +38% attacks on M365 in 2025. GITEX Africa 2025 exhibitor. **Attack surface:** ISP/hosting-first brand; cybersecurity = a portfolio line; reseller posture (Proofpoint partner). **Counter:** security-only doctrine, 31 capabilities, modern EN·FR estate.

## 4. The wider local set (tri-source track A)

- **CyberOne.ma — the only visible MSSP rival** (Agadir): SOC 24/7, managed NGFW/EDR-XDR, IAM/PAM, pentest, ISO 27001:2022 accompaniment, serving Agadir→Laâyoune; FR-first site. Counter: Casablanca base + true EN/FR delivery out-positions it. (cyberone.ma)
- **CybernityOne** (Casablanca + France, 2,198 LinkedIn followers): "sécuriser, anticiper, protéger" advisory; productizes cloud-IAM runtime governance (cybernity.io, AWS live, ~3s verdicts) — the most credible boutique. Counter/partner: beats advisory, loses on 24/7 MDR; referral-partner potential.
- **RMG Solutions** (Rabat, founded 2026, 2-10 staff): Odoo-first integrator + DGSSI/Loi 09-08 compliance marketing; cites DGSSI attack stats (useful ammunition, see §1); no SOC capability. (rmgsolutions.ma)
- **EKBLOCKS / Factosecure / NewTechIT** — share identical JS anti-bot infrastructure (same web agency); EKBLOCKS = Marrakech dev/blockchain shop with security as a side-order; the other two are near-invisible.
- **Invisible set (no discoverable footprint):** SecureWay (no DNS A record), S2M, HSTS, ProData Security, Adwebsecurity, plus **no public PASSI list anywhere reachable**. **Strategic consequence: the "SOC 24/7 Maroc / cybersecurity Morocco" search category is nearly empty — Harch can own Moroccan SOC search visibility within months.**
- **Novelis** — AI-automation (LeBrain) budget competitor, not a SOC rival; partnership candidate where AI/automation is the ask.

## 5. Boss watchlist (patrons, one line each — deep cards in research/osint-b-patrons.md)

| Patron | Role | Fresh signal (public) |
|---|---|---|
| **Ali El Azzouzi** | Founder/CEO Dataprotect | GITEX 2026 "vigie" profile; 8.5 MDH ministry win; CNSS baggage (Le Desk 4/2025); Abidjan since Feb 2023 |
| **Emmanuel Cheriet** | OCD Maghreb & Afrique de l'Ouest | Built the "Morocco as Africa cyber hub" narrative (2018-2022); 2025-26 personal press visibility ≈ zero |
| **Alex Boisserie** | DG OCD Maroc | Invisible in press; corporate brand speaks |
| **Nouhade Mechkour** | Directrice ICT Orange Maroc | Fronted the Nov 2026 cybersecurity activations (Afterworks, ECOWAS week) — the real Orange cyber face locally |
| **Karl U. Stanzick** | MD MTDS | AI-driven-threats event (Mar 2026, Hornetsecurity); Marix IXP heritage |
| **Général Abdellah Boutrig** | DG DGSSI (royal decree 1 Sep 2025) | VP of ANCA (African Network of Cybersecurity Authorities); opened ECOWAS Women-in-Cyber Week (Rabat, Nov 2026); loud threat-alert record (Fortinet VPN, Apple, WordPress, Nov 2026 attack wave) |
| **Omar Seghrouchni** | President CNDP | "No AI success without data protection"; data = new sovereignty front; commercial data reuse crackdown (Nov 2026); CNOPS attack → "political agenda" framing |
| **Ghita Slaoui** | President Women For Cyber Africa | "No strong cybersecurity without inclusion"; W-grow 6-month mentorship; ~9% of African cyber pros are women |
| **Amal El Fallah Seghrouchni** | Minister Delegate Digital Transition | Attended MaTeCC 2025 — do NOT confuse with CNDP's Seghrouchni |

## 6. Institutions & events

- **MaTeCC 2026 — Rabat, 2–3 Dec (ANCFCC), theme "L'avenir de la confiance numérique à l'ère de l'IA"** — École High-Tech + CyAN, with DGSSI, CNDP, ADD; patrons: Boutrig + Seghrouchni framing "two inseparable pillars of digital trust". Audience: public institutions, critical-infrastructure operators, CISOs/RSSIs, DPOs. (maroc24.com, La Vie Éco, 30 Nov 2026)
- **ECOWAS Women in Cybersecurity Week — Rabat 16–20 Nov 2026** — DGSSI × Smart Africa × World Bank; CERT/CSIRT governance, critical-infrastructure protection, cybercrisis simulations. (North Africa Post, MAP)
- **"Moroccan CISO Network" — no public trace found**; the real umbrella is **CyAN** (MaTeCC co-organizer). Individual CISOs surface via Orange Afterworks (~60 DSI, 12 Nov).
- **Q1 2027 events: none announced yet** — watch DGSSI/ADD channels; next anchor: GITEX Africa 2027 (Marrakech).
- **Orange Cybersecurity Week (Oct 2026)** and the Coaxis documentary (*Don't Go to the Police*) — Orange is seeding attack-fear marketing; expect the "350,000 French firms" stat in their sales decks — ours: Moroccan incidents, Moroccan response.

## 7. West-Africa expansion intel (track C)

1. **Dataprotect is a 3-year incumbent in Abidjan (since 2022-23)** — any Harch West-Africa play must be positioned against an established rival, not a fresh entrant. (~200 staff, 60% export — Telquel)
2. **Cybastion × Cisco opened a regional Cybersecurity Centre in Abidjan on 5 Nov 2026** (SOC + SIRT + training, 200,000-learner pipeline by 2030) — the flagship "SOC-from-scratch" anchor is taken; Harch's wedge = banking-sector compliance + bilingual MSSP depth. (itweb.africa)
3. **The compliance hook is enforced:** BCEAO banking commission issued sanctions (155th session, Sep 2026); PI-SPI payment-API homologation list updates (Nov 2026); UEMOA e-money issuers legally liable for agent-network fraud; Ghana's CSA fined EY GH¢360,000 + ORC GH¢240,000 (Aug 2026) for unlicensed cyber work. Licensing regimes are sales drivers. (bceao.int; financialafrik.com; modernghana.com)
4. **Entry playbook:** ISO 27001 + COBAC/BCEAO directives + bilingual delivery; anchor events: **Cyber Africa Forum 2027**, SIT Africa 2027. COBAC exact instruction text available via BCEAO Dakar documentation service (cobac.org parked).

## 8. Global leaders — the narrative they set (2026 Q4 refresh)

| Leader | Patron | Latest move (Oct-Dec 2026) | Harch localization |
|---|---|---|---|
| CrowdStrike | George Kurtz | **Acquiring Zscaler ~$43.9B all-stock (23 Nov 2026)** — "cybersecurity's operating system… largest AI safety and security company" | The anti-mega-platform position is now open for a challenger |
| Palo Alto Networks | Nikesh Arora | $4.5B Applied Compute acquisition; Cortex AgentiX ("98% MTTR reduction") | Platformization → localized 31-capability doctrine |
| Cloudflare | Matthew Prince | "Agentic cloud"; Q3 2026 results | Edge → local bilingual response |
| Fortinet | Ken Xie | "Network security is the foundation of AI security" | Foundation-first messaging |
| Orange (parent of OCD) | Christel Heydemann | **"Trust the Future" 2026-2030 launched from Casablanca** — Africa/ME digital leadership | They took our city for their launch stage; we are actually headquartered there |

**Borrowable 2027 language:** "agentic era", "trust", MTTR numbers — while every local rival still sells boxes, audits or hosting.

## 9. The SME battleground (updated)

- Mordor: SME = fastest org-size CAGR (15.67%). Orange answered with MicroSoc (XDR for all sizes) — though the "26 Nov 2026 Morocco relaunch" is UNVERIFIED in press (original Sep 2021), expect LinkedIn-amplified pressure.
- **Harch position (v17 site, live):** SMB industry page now carries the **anti-lock-in line + "what does leaving cost" FAQ (EN·FR 1:1)**; pricing page sells engagement shapes (3 shapes, 5 cost drivers, 4 buying steps, 0 blind quotes). The pulse ticker carries MDR/24-7 language on every page.
- **Next content move:** quantify response proof (MTTD/MTTR targets) on the incident-response page — rivals sell promises; publish numbers.

## 10. Harch attack map (site-level, v17 reality)

1. **Bilingual 1:1 EN·FR** — nobody in the local set runs a true 1:1 estate (Orange included). ✓ live (parity badge + FR estate)
2. **24/7 SOC + one-business-day response** — Law 05-20 makes response time a compliance topic. ✓ live via pulse ticker on every page
3. **31 capabilities, 9 industries, one doctrine** — anti-fragmentation vs VARs; platformization (Arora) localized. ✓ live
4. **Casablanca HQ, UTC+1 clock** — onshore proximity vs Orange's "hosted in Europe". ✓ live (footer clock; v17 keeps it on the classic design)
5. **Cinematic real-footage estate (v17)** — 15 licensed real clips across all hero families; no rival site in the market has a film-grade estate. ✓ live
6. **Interaction depth (v17)** — scroll progress, magnetic CTAs, tilt, staggered reveals, filmstrip controls, mega-menus, Ctrl+K search, explorers, wizards, 2-step forms — the "dry" complaint is structurally answered. ✓ live
7. **SME anti-lock-in positioning** — ✓ live (SMB page FAQ + pricing engagement shapes)
8. **Newsroom** — "Law 05-20: what a vital-infrastructure operator must prove" (EN·FR) — queued, the exact compliance query CISOs type.

## 11. Win-rate actions (next 7 days)

- [x] Roll back to the classic v11.4 site (single version, repo purged) — **DONE, live**
- [x] Cinematic film layer + interaction estate on the classic design — **DONE, live (v17)**
- [x] SME anti-lock-in counter-positioning (EN·FR) — **DONE, live**
- [x] OSINT v3 tri-source deepening — **DONE (this dossier)**
- [ ] MaTeCC 2026 (Dec 2-3, Rabat): attend/live-post; targets: Boutrig (DGSSI), Seghrouchni (CNDP), CyAN organizers, École High-Tech
- [ ] Publish EN·FR newsroom note: "Law 05-20: what a vital-infrastructure operator must prove"
- [ ] Publish MTTD/MTTR targets on the incident-response page
- [ ] Publish "how to verify your provider" (PASSI + qualification checklist) — fills the public-list gap, owns the search category
- [ ] Track patrons on LinkedIn: Azzouzi (public-sector wins), Mechkour (Orange activations), Stanzick (AI-threat line)
- [ ] Screen Cyber Africa Forum 2027 + SIT Africa 2027 for a first regional appearance (banking-compliance wedge, per §7)

---
*All figures and names from public sources as of 2026-12-01; UNVERIFIED marks mean no public confirmation. Verify before external use. Raw research tracks: osint-a-local-set.md, osint-b-patrons.md, osint-c-africa-global.md (lab copies).*
