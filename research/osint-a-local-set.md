# OSINT — Local Moroccan Cybersecurity Set (Competitive Brief for Harch Security)

**Subject:** Harch Security (harchsecurity.tech, Casablanca, EN/FR, 24/7 SOC)
**Date compiled:** 2026-12-01 · Public sources only · Research-only task
**Method & limitations:** Direct site fetches (curl), headless-browser (agent-browser) fetches, and LinkedIn *public guest* company pages. The research environment's IP (8.212.10.159) was soft-blocked by Google, Bing (decoy results), DuckDuckGo, Qwant, Brave, Ecosia, Yandex and archive.org (HTTP 429). Several .ma domains (inwi.ma, anrt.ma) resolve but refuse connection (likely geo-fencing). Claims that could not be independently confirmed are marked **UNVERIFIED**. "No public footprint" findings are themselves findings — verified as absence via the channels above.

---

## Deep cards

### 1. RMG Solutions (RMG SOLUTIONS SARL) — Rabat
**Services focus:** Odoo-certified integrator first, cybersecurity second: custom software dev, managed IT infrastructure/infogérance, cybersecurity audits, GRC. Self-declared expertise covers ISO 27001, "Conformité DGSSI", and Loi 09-08 data protection — i.e., compliance-led cyber for Moroccan SMEs, not MDR/SOC. ([rmgsolutions.ma/fr](https://rmgsolutions.ma/fr), schema.org Organization block)
**Founder/CEO:** Not published on site or LinkedIn guest page (no leadership names public). UNVERIFIED — none found.
**Certifications:** "Odoo certified" partner claim; no ISO 27001 or PASSI-style qualification evidenced (site markets ISO 27001 *accompaniment*, not certification). 
**2025–2026 moves:** LinkedIn lists the company as founded 2026 — a brand-new entrant ([LinkedIn](https://www.linkedin.com/company/rmg-solutions-sarl)). Active SME-focused content marketing: cites "800,000 DH lost by one Moroccan SME after one attack" and DGSSI stats — "cyberattacks in Morocco up 42% between 2023 and 2024; over 20.7M attempts detected in 2025" ([LinkedIn posts](https://www.linkedin.com/company/rmg-solutions-sarl)).
**Website languages:** FR/EN/AR declared (knowsLanguage fr, en, ar — schema.org). Site itself FR-first.
**Harch counter:** Harch's dedicated 24/7 SOC and pure-play security depth beats RMG's Odoo-first, compliance-paper positioning; RMG is a micro-agency (2–10 employees per LinkedIn) with zero SOC capability evidence.

### 2. SecureWay Maroc
**Status: essentially no verifiable public footprint.** secureway.ma and secureway-maroc.com have **no DNS A record** (verified via DoH lookup and direct probes, 2026-12-01). No LinkedIn company page found under plausible slugs (secureway-maroc, secureway return signup redirects — i.e., nonexistent). Search engines were unavailable from this environment (see header), so press mentions cannot be ruled out — **UNVERIFIED**. No website languages, services, certifications, founder, or 2025–2026 moves could be verified from public sources.
**Harch counter:** A competitor this invisible in search and social is a candidate Harch can outrank on "cybersécurité Maroc / SOC 24/7" queries within months; Harch's EN/FR site plus published SOC offering already leads whatever funnel SecureWay may run offline or via referrals.

### 3. EKBLOCKS (EKBlocks) — Marrakech
**Services focus:** LinkedIn: "Software Development Services | Cyber Security | Mobile App Development | Blockchain"; "company specializing in systems engineering and security, with particular expertise in management systems… 7+ years of experience (in Morocco and Europe)" ([LinkedIn guest page](https://www.linkedin.com/company/ekblocks)). Industry: IT Services & IT Consulting. Positioning is digital-transformation broad, security as one line.
**Founder/CEO:** Not public (no leadership on guest page). UNVERIFIED.
**Certifications:** None evidenced publicly. Website [ekblocks.com](https://ekblocks.com) is live (HTTP 200) but every path — homepage, robots.txt, sitemap.xml — sits behind the same aggressive JS anti-bot gate ("One moment, please…", identical infrastructure also seen on factosecure.com and newtechit.ma — suggests a shared hosting/web platform, possibly the same web agency). Headless Chrome does not clear it, so site claims couldn't be read.
**2025–2026 moves:** Founded 2021 per LinkedIn; 11–50 employees claimed, though only 2 visible on LinkedIn. No 2025–2026 announcements verifiable. UNVERIFIED.
**Website languages:** Unknown (site unreadable behind challenge). LinkedIn EN/FR.
**Harch counter:** EKBLOCKS sells security as a side-order to dev/blockchain work; Harch's 24/7 SOC, EN/FR, Casablanca enterprise focus out-specializes them for buyers who need accountable security operations, not a dev shop's security module.

### 4. Novelis (Maroc presence UNVERIFIED) — LeBrain publisher
**Services focus:** French digital/AI company; editor of **LeBrain**, an enterprise AI platform (agent reasoning + automation + process intelligence), with declared expertise in **cybersécurité**, automation, architecture ([novelis.io](https://www.novelis.io/)). Security appears as an embedded/governance topic inside AI automation, not a standalone MSSP line.
**Founder/CEO:** Not captured from public pages fetched. UNVERIFIED.
**Certifications:** None evidenced on reachable pages. UNVERIFIED.
**2025–2026 moves:** Current flagship is the LeBrain platform push (six modules: ARIA, Studio, Digital Solutions, Legacy, Hub + Gouvernance) — an AI-first 2025–2026 pivot visible on the live site ([novelis.io](https://www.novelis.io/)).
**Website languages:** FR/EN with a language switcher (novelis.io, FR default).
**Morocco presence:** A "Novelis Maroc" Casablanca office is commonly referenced, but the contact page fetch did not surface it and search engines were blocked — **UNVERIFIED**.
**Harch counter:** Novelis competes for the AI-automation budget, not the SOC budget; if it resells security, it's embedded. Harch should win head-to-head on pure security ops and can partner where AI/automation is the ask.

### 5. Factosecure
**Status: minimal verifiable footprint.** Domain [factosecure.com](https://factosecure.com) resolves and returns HTTP 200, but all content (homepage, robots.txt, sitemap.xml) is hidden behind the same JS anti-bot gate as ekblocks.com and newtechit.ma — identical spinner/challenge markup, implying shared hosting or web agency (verified 2026-12-01). No LinkedIn company page found under slug "factosecure" (signup redirect = nonexistent). No founder, certifications, languages, or 2025–2026 moves verifiable from public sources. **UNVERIFIED** — treat name, existence of live domain, and shared-infrastructure observation as the only verified facts.
**Harch counter:** Same as SecureWay: no discoverable offer, no SOC story, no certifications in public view. Harch's published service catalogue and bilingual site should own the search-visibility gap.

### 6. Cybernity / CybernityOne — Casablanca + France
**Services focus:** LinkedIn (Computer and Network Security, Casablanca-Settat, 2,198 followers): "10+ years' experience serving French and Moroccan companies… double implantation in France and Morocco… trois piliers: sécuriser, anticiper et protéger… accompagnement stratégique sur mesure" ([LinkedIn](https://www.linkedin.com/company/cybernityone)). A live product site, [cybernity.io](https://cybernity.io), markets **runtime governance for cloud privilege changes** — evaluating AWS IAM changes (Azure live-ish/GCP "planned"), read-only, verdicts in ~3s, immutable evidence records. The cybernity.io ↔ CybernityOne linkage is plausible but **UNVERIFIED** (no Website field captured on guest page).
**Founder/CEO:** Not public via guest page. UNVERIFIED.
**Certifications:** None evidenced on reachable pages.
**2025–2026 moves:** A cloud-IAM governance product with interactive public demo ("Run the seven cases") indicates a productization push in 2025–2026 ([cybernity.io](https://cybernity.io)); only 4 employees visible on LinkedIn — small, product-led.
**Website languages:** cybernity.io is EN; LinkedIn FR.
**Harch counter:** CybernityOne plays the cloud-IAM/governance niche with a France-facing brand; Harch's 24/7 SOC + FR/EN + local Casablanca response beats them for managed detection & response, while their CNAM/CNAM-style advisory could actually be a referral partner.

### 7. CyberOne.ma — Agadir (MSP/MSSP)
**Services focus:** The clearest MSSP analogue in this set: managed NGFW (firewall-as-a-service), managed EDR/XDR, **SOC 24/7**, IAM/PAM, pentest & security audits, ISO 27001:2022 accompaniment, Microsoft 365 managed, infogérance/helpdesk, and custom AI web/mobile apps ([cyberone.ma](https://cyberone.ma), schema.org LocalBusiness + OfferCatalog).
**Founder/CEO:** Not public on site. UNVERIFIED.
**Certifications:** Sells ISO 27001:2022 *accompaniment* (not claimed certification); no PASSI/DGSSI qualification evidenced.
**2025–2026 moves:** Site is freshly SEO-structured (rich schema.org, service pages for Agadir/Marrakech/Casablanca/Rabat/Dakhla/Laâyoune, phone +212 673 27 41 16, support advertised 24/7 incl. Sundays) — an active local-market expansion play ([cyberone.ma](https://cyberone.ma)).
**Website languages:** FR (FR-first copy), EN declared in schema availableLanguage.
**Harch counter:** Closest direct competitor profile (MSSP + SOC 24/7), but based in Agadir with a one-man-band footprint and FR-only content depth; Harch's Casablanca presence + true EN/FR bilingual delivery + 24/7 SOC differentiates for corporates and international clients.

### 8. NewTechIT (newtechit.ma)
**Status: minimal verifiable footprint.** Domain [newtechit.ma](https://newtechit.ma) live (HTTP 200) but fully hidden behind the same JS anti-bot gate as ekblocks.com and factosecure.com (identical challenge markup; verified across homepage, robots.txt, sitemap.xml). No LinkedIn page found under slug "newtechit". No services, founder, certifications, languages, or 2025–2026 moves verifiable from public sources. **UNVERIFIED** — existence of live domain + shared challenge infrastructure are the verified facts. Notably, three "Moroccan cybersecurity" names (EKBLOCKS, Factosecure, NewTechIT) sit on what looks like the same web platform — possibly one agency's client roster; if so, their collective SEO surface is one outage away from zero.
**Harch counter:** Undifferentiated and undiscoverable online; Harch's documented SOC offering, bilingual site, and case studies make it the default visible choice in any comparison the buyer can actually research.

---

## Short profiles

**S2M Maroc (payment security).** Could not be verified: s2m.ma has no DNS record; www.s2m.ma connection fails; s2m.com is an unrelated Japanese site; no LinkedIn slug found. No public services/certification/2025–2026 claims could be cited. **UNVERIFIED** — likely trades via banks/monétique channels rather than the public web. **Harch counter:** payment-ecosystem security is a niche Harch can enter publicly with PCI-DSS advisory content S2M doesn't publish.

**Inwi Business security.** inwi.ma resolves (105.73.34.24 via DoH) but the connection is refused from this research environment (likely geo-fencing); business.inwi.ma unreachable. No verified page for their B2B security portfolio. **UNVERIFIED** beyond operator status. **Harch counter:** telco security bundles (via operator) vs Harch's vendor-neutral MSSP posture — Harch should market independence from telco lock-in.

**Maroc Telecom cybersecurity.** Enterprise security offer exists at [iam.ma/fr/entreprises/securite](https://www.iam.ma/fr/entreprises/securite) but is gated by a Cloudflare managed challenge ("Just a moment…") — the URL is real, content unreadable from here. **UNVERIFIED** details. **Harch counter:** same vendor-neutral argument vs the incumbent telco; emphasize response time and SOC transparency.

**HSTS Maroc.** No DNS (hsts.ma, hsts-maroc.com/.ma), no LinkedIn slug found. Zero discoverable public footprint from available channels. **UNVERIFIED.** **Harch counter:** not a factor in any online comparison today.

**ProData Security.** No DNS (prodata.ma, prodata-security.com/.ma, prodatasecurity.ma), no LinkedIn slug found. **UNVERIFIED.** **Harch counter:** invisible online — Harch takes the search category by default.

**Adwebsecurity.** No DNS (adwebsecurity.com/.ma, adweb.ma, adwebsecurity.fr), no LinkedIn slug found. **UNVERIFIED.** **Harch counter:** no measurable presence; no active competitive threat online.

---

## PASSI / DGSSI qualified-provider list
**Not retrieved.** Morocco's DGSSI does not publish a French-style public "PASSI" list at a reachable address: dgsi.gov.ma, dgssi.ma, cybersecurity.ma, cnc.gov.ma, dgcnc.ma all fail DNS from this environment; anrt.ma resolves (102.165.189.39) but refuses connections. DGSSI is publicly *quoted* (via RMG Solutions' LinkedIn post citing "20.7M attack attempts detected in 2025, +42% YoY 2023–2024" — [LinkedIn](https://www.linkedin.com/company/rmg-solutions-sarl)), confirming DGSSI actively publishes national threat statistics, but the current qualified/registered provider list itself is **UNVERIFIED / not publicly retrievable from this environment**. Action: re-check from a non-flagged IP or a Moroccan VPN; monitor ANRT/DGSSI for a formal qualification scheme.

## Other 2025–2026 Moroccan incidents (beyond April 2025 CNSS)
Press search was impossible from this environment (all news-search engines blocked). The only verified adjacent signal is the DGSSI statistic above (20.7M detected attempts in 2025) — a threat-volume figure, not a named incident. **No additional named 2025–2026 breach could be verified.** Action: sweep Medias24, Le Matin, TelQuel, Le360 from a clean IP.

## Net read for Harch
Of 14 targets, only **CyberOne.ma** is a visible MSSP competitor; **CybernityOne** is a credible France-Morocco boutique; **RMG Solutions** is a newborn compliance generalist. SecureWay, Factosecure, NewTechIT, S2M, HSTS, ProData and Adwebsecurity are effectively invisible online. The Moroccan security-buying search landscape is wide open for a bilingual, SOC-led brand.
