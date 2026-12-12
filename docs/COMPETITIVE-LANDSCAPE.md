# Paysage concurrentiel — Harch Security

**Date de la recherche : 12 décembre 2026.** Ce document recense les concurrents et acteurs comparables de Harch Security (harchsecurity.tech), en deux catégories : (A) spécialistes de la crypto post-quantique (PQC) — concurrents directs de la migration ; (B) plateformes de cybersécurité généralistes — benchmark de structure et de profondeur de site. Toutes les sources citées ont été réellement ouvertes le 12/12/2026 (HTTP direct) ; les données introuvables sont marquées « non confirmé » — aucun chiffre n'est inventé.

## Points saillants du marché (déc. 2026)

- **Urgence réglementaire** : le 2 déc. 2026, la NSA et huit géants (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) ont appelé publiquement à accélérer la migration PQC « dès que possible » ; Microsoft a annoncé porter sa propre migration à **2029** (presse, juil. 2026).
- **Consolidation massive** : Palo Alto Networks a racheté CyberArk (25 Md$, clôturé févr. 2026) — donc Venafi (1,54 Md$, oct. 2024) devient « Palo Alto NGTS » ; Google a clôturé le rachat de Wiz (32 Md$, mars 2026).
- **Argent qui coule sur la crypto-agilité** : Keyfactor lève **plus d'1 Md$** (Summit Partners, juil. 2026) ; QNu Labs ~21 M$ (sept. 2026) ; evolutionQ 5,5 M$ (oct. 2026).
- **Standards en place** : FIPS 203/204/205 finalisés (août 2024, NIST), IR 8547 en vigueur, format CBOM normalisé dans CycloneDX — l'inventaire cryptographique devient un standard d'achat.

---

## A) Spécialistes PQC / crypto post-quantique (18 acteurs)

Légende proximité avec l'offre Harch (CBOM / assessment / séquençage de migration) : ●●● élevée · ●● moyenne · ● faible.

| # | Acteur | HQ / Pays | Site | Focus précis | Financement / taille | Proximité | Différenciation (1 ligne) |
|---|--------|----------|------|--------------|---------------------|-----------|---------------------------|
| 1 | **SandboxAQ** | États-Unis (spin-off d'Alphabet, 2022 ; ville non confirmée) | sandboxaq.com | Suite « AI + quantique » dont gestion cryptographique / sécurité quantum-safe ; navigation quantique (AQNav), simulations IA | 500 M$ (2023) + 300 M$ (déc. 2024) + 450 M$ Series E (avr. 2025 : Ray Dalio, BNP Paribas, Google, NVIDIA…) + prix CHIPS Act 500 M$ (juin 2026) | ●●● | Empire multi-vertical au-delà de la crypto — pas un pur spécialiste de la migration |
| 2 | **ISARA** | Waterloo, Ontario, Canada | isara.com | « Quantum readiness & cryptographic management » : inventaires cryptographiques, validation d'architecture, PQC embarqué/hybride ; partenaires Utimaco, TOPPAN/NICT, ODIN (Taiwan) | non confirmé | ●●● | Intégrateur/OEM orienté systèmes embarqués plutôt que plateforme de séquençage SaaS |
| 3 | **PQShield** | Oxford, Royaume-Uni | pqshield.com | IP PQC pour silicium, réseaux, data centers et edge — « co-auteurs des standards NIST » | 20 M$ (2022) + 37 M$ (2024, mené par Addition ; clients AMD, Microchip, Collins Aerospace, NTT Data…) | ●● | Vend la puce et les bibliothèques, pas le programme de migration |
| 4 | **QuSecure** | San Mateo, Californie, États-Unis | qusecure.com | QuProtect : « Recon » (inventaire algorithmes/protocoles/certificats), « Resilience » (bascule trafic ML-KEM/ML-DSA), « Reporting : un CBOM CycloneDX mappé sur les mandats » ; 1er déploiement PQC sur système gouvernemental US (NORAD/NORTHCOM, 2022) | Series A 28 M$ (fév. 2025) | ●●● | Le concurrent-outillage le plus proche : migration « by policy » sans reconstruire les systèmes |
| 5 | **Quantropi** | Ottawa, Ontario, Canada | quantropi.com | Plateforme QiSpace / « TrUE Quantum Security » (chiffrement à entropie quantique QEEM) ; partenariat Nokia (2026) | Introduction en bourse via fusion avec Mandeville (avr. 2026) ; subvention FedDev Ontario ≤ 850 K$ | ●● | Chiffrement propriétaire « dès aujourd'hui » plutôt que migration normative NIST |
| 6 | **Crypto4A** | Canada (ville non confirmée) | crypto4a.com | HSM « quantum-first » — 1re validation FIPS 140-3 niveau 3 pour un module HSM quantum-safe (août 2026) ; QxVault (gestion de secrets souveraine) | non confirmé | ●● | Matériel souverain canadien (conçu/fabriqué au Canada) — pas de couche assessment |
| 7 | **Qrypt** | États-Unis (non confirmé) | qrypt.com (site protégé) | Chiffrement « quantum-safe » ; extension aux plateformes embarquées NVIDIA Jetson (mars 2026) | non confirmé | ● | Aléa quantique / encryption, pas d'inventaire ni de CBOM |
| 8 | **evolutionQ** | Canada (non confirmé) | evolutionq.com | Services d'évaluation du risque quantique et de roadmaps (« quantum risk management », « original drivers ») ; clients Bradesco, Bank of Canada | 5,5 M$ (oct. 2026, mené par Quantonation) | ●●● | Cabinet de conseil expert (fondateurs historiques du domaine), pas d'outil SaaS |
| 9 | **CryptoNext Security** | France | cryptonext-security.com | PQC + crypto-agilité (bibliothèques et outils) ; 1er télégramme diplomatique chiffré PQC Paris–Washington, messagerie PQC OTAN, VPN IPsec PQC | 13 M€ (2023 : Quantonation, AXA Venture Partners, Auriga, Kensho) | ●●● | Le concurrent français dédié — orienté composants intégrables, pas assessment mesurable |
| 10 | **QNu Labs** | Inde (ville non confirmée) | qnulabs.com | QKD + QRNG + PQC ; 1er réseau commercial quantum-safe télécom indien ; déploiements armée/gouvernement | ~21 M$ (₹200 crore, Series A1 sept. 2026 : National Quantum Mission, Speciale Invest) | ●● | Souveraineté indienne + matériel QKD, hors champ « NIST-first » |
| 11 | **Quantum Xchange** | États-Unis (non confirmé) | quantumxc.com (site protégé) | Phio TX — plateforme de gestion cryptographique PQC, 1re certifiée EUCC (nov. 2026) ; distribution gouvernementale via Carahsoft | non confirmé | ●●● | Agrégation/routeur crypto pour le marché gouvernemental US |
| 12 | **Keyfactor** | États-Unis | keyfactor.com (403) | Découverte cryptographique, PKI et cycle de vie des certificats (« de bout en bout : discovery, issuance, management ») ; solution conjointe avec IBM Consulting « PQC readiness » (janv. 2026) | **> 1 Md$** (juil. 2026, Summit Partners) ; > 200 M$ levés au total | ●●● | PKI / identités machines — inventaire profond mais pas de séquenceur multi-domaines |
| 13 | **Venafi** (→ Palo Alto NGTS) | Salt Lake City, Utah, États-Unis | venafi.com | Gestion des identités machines (certificats TLS) ; racheté par CyberArk 1,54 Md$ (oct. 2024), lui-même racheté par Palo Alto Networks 25 Md$ (annoncé juil. 2025, clôturé févr. 2026) — devient « NGTS/Idira » | filiale de Palo Alto Networks | ●●● | La marque s'efface dans la plateforme du géant — opportunité pour les indépendants |
| 14 | **Thales (Luna HSM)** | La Défense, France | thalesgroup.com | HSM Luna — lancement de **Luna 8** « for Post-Quantum Cryptography Readiness » (août 2026) ; agilité cryptographique, identité digitale | Groupe : CA 22,13 Md€ (2025) ; 83 000 employés | ●● | Composant (HSM) d'un mastodonte défense — partenaire potentiel plus que rival direct |
| 15 | **Entrust** | Shakopee, Minnesota, États-Unis | entrust.com (403) | PKI, identité digitale ; « Cryptographic Security Platform » étendue au risque PQC et à la compliance (sept. 2026) ; alliance avec IBM (mai 2026) | Privé (Thoma Bravo) ; CA ~916,7 M$ (2024) ; ~3 000 employés | ●● | PKI entreprise traditionnelle — lourd, pas de scan live ni de SaaS léger |
| 16 | **IBM Quantum Safe** | Armonk, New York, États-Unis | ibm.com/quantum/quantum-safe | **Quantum Safe Explorer** (identifier les actifs crypto dans le code source, exposer les algorithmes vulnérables), **Cryptography Manager** (migration actionnable, « mesurable »), **Proxy** (protection d'applications) | IBM : CA 67,54 Md$ (2025) ; 264 300 employés | ●●● | L'offre la plus comparable côté outils — mais verrouillée sur l'écosystème IBM (mainframes, IBM Consulting) |
| 17 | **Microsoft** | Redmond, Washington, États-Unis | microsoft.com | Migration PQC interne accélérée à **2029** (presse juil. 2026) ; pilote TLS PQC + Trusted Root Program ; blog « post-quantum authentication » (oct. 2026) ; co-signataire de l'appel NSA du 2 déc. 2026 | Groupe : CA 331,8 Md$ (2026) ; 223 000 employés | ●● | PQC intégré aux produits (Windows, Azure) — pas de service d'assessment pour des tiers |
| 18 | **Synopsys** | Sunnyvale, Californie, États-Unis | synopsys.com | Sécurité logicielle / analyse de code — page éditoriale « What is PQC » (positionnement sur la détection d'algorithmes vulnérables dans le code) | CA 9,774 Md$ (2026) ; ~24 725 employés | ● | La brique analyse de code en amont, pas le programme de migration |

**Surveillance complémentaire** : ID Quantique (Genève ; QRNG/QKD, filiale contrôlée par IonQ depuis mai 2025) et QuintessenceLabs (Australie ; lettre d'intention d'acquisition par SEALSQ, nov. 2026) confirment la consolidation du segment matériel quantique — source Wikipedia (ID Quantique) et presse (RSS).

---

## B) Plateformes cybersécurité généralistes (10 acteurs)

| # | Acteur | HQ / Pays | Site | Focus / plateforme | Taille (sources ouvertes) | Angle de benchmark pour Harch |
|---|--------|----------|------|--------------------|--------------------------|-------------------------------|
| 1 | **CrowdStrike** | Austin, Texas, États-Unis | crowdstrike.com | Falcon — XDR cloud/AI-native (« endpoints, cloud workloads, identities, data ») ; « We Stop Breaches » | CA 4,81 Md$ (2026) ; 10 698 employés | La promesse unique et mémorisable + un score de risque unifié — l'étalonnage de la « mesurabilité » |
| 2 | **Palo Alto Networks** | Santa Clara, Californie, États-Unis | paloaltonetworks.com | Cortex XSIAM/XDR, Prisma SASE/Cloud, Zero Trust — + CyberArk (« Idira ») et Venafi (NGTS) machine identity | CA 9,22 Md$ (2025) ; 16 068 employés | Le consolidateur « plateforme unique » — et désormais présent sur l'identité machine (frôle le PQC) |
| 3 | **Zscaler** | San Jose, Californie, États-Unis | zscaler.com | Zero Trust / SASE en cloud (« secure digital transformation ») | CA 2,17 Md$ (2024) ; 7 348 employés | La discipline d'un positionnement mono-promesse (zero trust) |
| 4 | **Wiz** | New York, États-Unis | wiz.io | Sécurité cloud « agentless » devenue « AI cybersecurity / plateforme agentic » (code + cloud + runtime) | CA 500 M$ (2024) ; ~1 800 employés ; rachat par Google/Alphabet 32 Md$ clôturé mars 2026 | La narration marketing la plus efficace du marché + l'acquisition record (32 Md$) |
| 5 | **Okta** | San Francisco, Californie, États-Unis | okta.com | Identité (Okta + Auth0) : accès, authentification, automatisation | CA 2,92 Md$ (2026) ; 6 366 employés | Un seul des 7 domaines Harch (Identity) porté à lui seul — preuve de la valeur du focus |
| 6 | **Cloudflare** | San Francisco, Californie, États-Unis | cloudflare.com | Edge, réseau et Zero Trust ; page de test d'accord de clé post-quantique (X25519MLKEM768) ; signataire de l'appel NSA du 2 déc. 2026 | CA 2,168 Md$ (2025) ; 5 156 employés | L'opérateur qui déploie déjà le PQC à l'échelle — pont naturel vers l'offre scan TLS de Harch |
| 7 | **Fortinet** | Sunnyvale, Californie, États-Unis | fortinet.com | FortiGate / Security Fabric / SASE — « cybersecurity everywhere » (dispositif, données, apps) | CA 6,80 Md$ (2025) ; 14 138 employés | La couverture exhaustive « du datacenter au home office » + base matérielle |
| 8 | **SentinelOne** | Mountain View, Californie, États-Unis | sentinelone.com | Endpoint/XDR AI-native | CA 821 M$ (2025) ; ~2 800 employés | L'IA comme axe de différenciation unique (site inaccessible au crawl — voir Wikipédia) |
| 9 | **Microsoft Security** | Redmond, Washington, États-Unis | microsoft.com/en-us/security | Defender/Entra/Sentinel — « Cybersecurity for AI and agentic security : SecOps, identity, data, cloud, endpoint » | Groupe : CA 331,8 Md$ (2026) ; 223 000 employés | L'intégration produit native par défaut — le rival structurel de toute plateforme |
| 10 | **Check Point** | Tel Aviv, Israël | checkpoint.com | Réseau, cloud, AI security, exposure management, email — catalogue multi-domaines | CA 2,725 Md$ (2025) ; 6 825 employés | Le vétéran multi-domaines — structure de site la plus comparable à la grille 7-domaines de Harch |

---

## C) Note de positionnement (5 lignes)

1. **Espace vide réel** : aucun acteur recensé ne combine, sous une seule offre, un programme de sécurité **mesurable de bout en bout** (7 domaines), un **CBOM vivant**, un **séquenceur de migration** et un **scan TLS live** — les spécialistes vendent une brique (HSM, IP silicium, PKI, conseil), les géants vendent du périmètre.
2. **La « mesurabilité » comme signature** : là où CrowdStrike vend un score opaque et QuSecure un rapport CBOM standard, Harch peut vendre la **preuve vérifiable** (actifs inventoriés, chemins de dépendances, artefacts hachés, progression chiffrée du séquençage) — personne d'autre n'expose ce niveau de granularité.
3. **Colonne vertébrale normative** : CBOM CycloneDX + NIST IR 8547 + FIPS 203/204/205 et les échéances 2030/2035 ; l'appel NSA du 2 déc. 2026 (« immediate », CNSA 2.0) donne un terrain de campagne « urgence réglementaire » daté et sourcé.
4. **Double culture EN/FR** : knowledge center bilingue (13 pages) et couverture francophone jusqu'au Maghreb (loi marocaine 09-08 déjà traitée) — un angle que ni IBM, ni Microsoft, ni Entrust ne servent en priorité et que seul CryptoNext (FR, orienté composants) occupe partiellement.
5. **Ne pas se battre sur le terrain des géants** : Harch = l'atelier d'ingénierie de la migration PQC avec preuve ; Palo Alto/Google rachètent tout ce qui bouge (Venafi, CyberArk, Wiz) — être l'indépendant mesurable (ou la cible un jour) plutôt que le clone de plateforme.

---

## Sources (toutes ouvertes le 12/12/2026)

### Sites officiels des acteurs (HTTP 200)
- https://www.sandboxaq.com/ · https://www.sandboxaq.com/about-us/
- https://www.isara.com/ · https://www.isara.com/contact/ (siège : Waterloo)
- https://www.pqshield.com/
- https://quantropi.com/ (siège : Ottawa — pied de page)
- https://crypto4a.com/ (produits QxVault/HSM, « engineered in Canada »)
- https://qusecure.com/ (QuProtect, Recon/Resilience/Reporting CBOM)
- https://evolutionq.com/ (services de roadmap/résilience crypto)
- https://www.venafi.com/ (redirection vers Palo Alto NGTS)
- https://www.cryptonext-security.com/ · https://www.cryptonext-security.com/about/ (financements et déploiements)
- https://qnulabs.com/
- https://www.ibm.com/quantum/quantum-safe (Explorer / Cryptography Manager / Proxy)
- https://www.synopsys.com/glossary/what-is-post-quantum-cryptography.html
- https://www.crowdstrike.com/ · https://www.paloaltonetworks.com/ · https://www.zscaler.com/ · https://www.wiz.io/ · https://www.okta.com/ · https://www.cloudflare.com/ · https://www.fortinet.com/ · https://www.checkpoint.com/ · https://www.microsoft.com/en-us/security
- https://harchsecurity.tech/ (positionnement PQC de Harch vérifié)

### Presse (articles ouverts)
- https://techcrunch.com/2024/06/20/pqshield-secures-37m-more-for-quantum-resistant-cryptography/ (+ tag https://techcrunch.com/tag/pqshield/ : 20 M$, 2022)
- https://thequantuminsider.com/2025/04/04/sandboxaq-raises-450-million-in-series-e-round-expands-investor-base/
- https://siliconangle.com/2026/07/07/encryption-management-startup-keyfactor-raises-1b-funding/
- https://siliconangle.com/2026/01/22/keyfactor-ibm-consulting-launch-joint-solution-accelerate-post-quantum-cryptography-readiness/
- https://www.microsoft.com/en-us/security/blog/2026/10/08/post-quantum-authentication-why-organizations-should-start-testing-certificate-ecosystems-now/

### Wikipédia (articles ouverts)
- SandboxAQ (via « Jack Hidary ») · Venafi · CyberArk · Palo Alto Networks · Thales Group · Entrust · IBM · Microsoft · Synopsys · CrowdStrike · Zscaler · Okta, Inc. · Cloudflare · Fortinet · SentinelOne · Check Point · Wiz (company) · ID Quantique · Post-quantum cryptography (standards août 2024, appel conjoint NSA du 2 déc. 2026)

### Référentiels normatifs (ouverts)
- https://csrc.nist.gov/pubs/ir/8547/final (NIST IR 8547)
- https://csrc.nist.gov/pubs/fips/203/final (FIPS 203 / ML-KEM)
- https://cyclonedx.org/capabilities/cbom/ (CBOM)

### Faits issus de flux Google News (RSS réellement interrogés le 12/12/2026 — titres de presse cités dans le texte)
- Requêtes : « Keyfactor raises », « QuSecure raises », « Quantropi funding », « Qrypt raises », « ISARA post-quantum », « SandboxAQ raises », « evolutionQ quantum safe », « Crypto4A quantum », « Quantum Xchange », « QNu Labs funding », « Entrust post-quantum », « Thales post-quantum Luna », « Microsoft post-quantum migration », « Synopsys post-quantum », « QuintessenceLabs », « post-quantum cryptography migration vendor » (base : https://news.google.com/rss/search?q=…)
- Faits appuyés par ces titres : Keyfactor >1 Md$ (SiliconANGLE/PR Newswire, juil. 2026) ; QuSecure Series A 28 M$ (HPCwire, fév. 2025) ; Thales Luna 8 (Quantum Computing Report/The Quantum Insider/SiliconANGLE, août 2026) ; Crypto4A FIPS 140-3 L3 (Quantum Computing Report, août 2026) ; Quantum Xchange EUCC (Quantum Computing Report, nov. 2026) ; QNu ₹200 crore (The Quantum Insider, sept. 2026) ; Quantropi–Mandeville (The Quantum Insider, avr. 2026) ; evolutionQ 5,5 M$ (PEI, oct. 2026) ; Entrust platform PQC (FF News, sept. 2026) ; Microsoft 2029 (The Hacker News, juil. 2026) ; QuintessenceLabs–SEALSQ (The Quantum Insider, nov. 2026).

> **Note de méthode** : recherches effectuées par interrogation HTTP directe (pas de moteur généraliste accessible depuis l'environnement) ; les sites qrypt.com, keyfactor.com, entrust.com, quantumxc.com et sentinelone.com ont refusé le crawl (403/429) — leurs données proviennent des sources alternatives ci-dessus ou sont marquées « non confirmé ».
