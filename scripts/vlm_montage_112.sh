#!/bin/bash
# VLM QC des planches-contact Chantier 112 — $1 = montage file
z-ai vision -p "This is a contact sheet of candidate photographs for a serious, world-class cybersecurity company website (post-quantum cryptography). Each thumbnail has a label like 'slot--N' printed above it (dark bar). Examine every labeled thumbnail and judge: real photographic quality (lighting, composition, sharpness), subject authenticity (no clipart, no cheesy stock, no text-heavy images, no tourist snapshots, no dated-looking photos), and fit for the intended website slot. Judge each candidate honestly — if all candidates in a row are weak, say so and pick the least bad, or say NONE.

Slot intents:
- band-join: engineers at work (about/join band)
- blog-law-proof: cover article on official legal gazette publication
- blog-morocco-data: cover article on Morocco data protection law (Casablanca modern)
- blog-nist-8547: cover on NIST post-quantum migration guidance (quantum computer hardware)
- blog-outsourcing: cover on IT outsourcing security controls (professional meeting)
- blog-passi-verify: cover on verifying a security provider (audit/inspection)
- blog-ransomware: cover on ransomware defense (data backup/tape storage)
- blog-rsa-hides: cover on cryptographic inventory (macro circuit board/chip)
- blog-zero-trust: cover on zero trust architecture (server room)
- careers: software engineer at work
- cat-architecture: security architecture category banner (modern building)
- cat-cloud: cloud security banner (data center racks)
- cat-cryptography: cryptography banner (quantum computer/crypto hardware)
- cat-data: data security banner (storage servers)
- cat-endpoint: endpoint security banner (laptop workspace)
- cat-identity: identity security banner (biometrics)
- cat-network: network security banner (switches/cabling)
- cat-operations: security operations banner (control room monitors)
- cat-threat: threat intelligence banner (analyst screens)
- company-about: modern technology office
- hero-datacenter: homepage hero (data center aisle)
- ind-education: education sector banner (campus)
- ind-energy-utilities: energy sector banner (power grid/pylons)
- ind-financial-services: finance sector banner (financial district)
- ind-healthcare: healthcare sector banner (hospital tech)
- ind-manufacturing: manufacturing banner (industrial robots)
- ind-public-sector: public sector banner (government building)
- ind-retail-ecommerce: retail banner (warehouse/conveyor)
- ind-small-medium-business: SMB banner (small team office)
- ind-transportation-logistics: transport banner (container port)
- platform: platform banner (network patch panel/fiber)

Answer format — one line per slot present in the sheet:
'slot: PICK N — one-line reason; also-ran: M(reason)... ; quality: good/ok/weak'
Then a final line 'SHEET-VERDICT: ...' summarizing overall photographic quality." -i "$1" 2>&1 | grep -v "^🚀\|^✅\|^🔎"
