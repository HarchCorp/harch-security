# -*- coding: utf-8 -*-
"""Harch Security — Chantier 36 : scanneur d'exposition cryptographique.

Free live TLS scan page (EN/FR) backed by /api/scan (Vercel Python function).
One hostname, one handshake, published properties only — classified against
the same NIST IR 8547 knowledge base as harch-crypto-engine and CryptoMap.
No invented data: every verdict cites the published NIST schedule; unknown
algorithms get an explicit "no verdict issued".
"""

SCAN_PAGE = {
 "en": dict(
   eyebrow="Free scan — no signup",
   title="Post-Quantum TLS Scan",
   claim="Enter a hostname. One handshake per layer, published properties only — where your endpoint stands against the NIST IR 8547 schedule, on both the identity layer and the transport layer.",
   intro="NIST IR 8547 (final, October 2026) deprecates every quantum-vulnerable public-key algorithm after 2030 and disallows it after 2035 — at any key size. Most teams cannot list where RSA and ECC sit in their own estate. This scan answers the first question for one externally reachable endpoint: your certificate's signature algorithm, its public key family and size, the negotiated cipher suite, and the TLS version — each classified against the published schedule. An endpoint can be post-quantum on one layer and exposed on the other; the pair is what a reader of your traffic actually sees.",
   legal="What this is and is not: one TLS handshake per layer against the hostname you enter, reading the published properties your endpoint already announces. No probing, no testing of implementations, no attempt to break, stress or weaken any cryptographic mechanism — that boundary is the same charter the whole branch operates under. The scan sends your hostname to our scan function and nothing else; results are not stored, logged, or retained.",
   form_host_label="Hostname to scan",
   form_placeholder="example.com",
   form_button="Scan this host",
   form_running="Scanning…",
   form_note="Public TLS endpoints only (port 443). Plain hostnames — internationalized domain names are not accepted.",
   err_empty="Enter a hostname first.",
   err_invalid="That does not look like a plain public hostname — letters, digits, dots and hyphens only.",
   err_network="The scan function could not reach that host.",
   err_dns="Hostname not resolvable — check the spelling.",
   err_timeout="No TLS answer within 8 seconds.",
   err_refused="Connection refused on port 443.",
   err_generic="Scan failed: ",
   res_title="Scan result",
   res_for="for",
   res_at="scanned",
   res_ms="ms",
   res_verdict_quantum=dict(
     k="VERDICT",
     t="Quantum-vulnerable public-key cryptography in use",
     d="The certificate on this endpoint carries public-key mechanisms that NIST IR 8547 deprecates after 2030 and disallows after 2035. Harvest-now-decrypt-later applies to every recorded handshake from today."),
   res_verdict_clean=dict(
     k="VERDICT",
     t="No quantum-vulnerable finding on this surface",
     d="For the one endpoint scanned, no quantum-vulnerable finding was identified on either layer (certificate or key exchange). This is one surface, not an estate — code, SSH keys, internal services and the CA chain can still carry RSA/ECC."),
   res_verdict_error=dict(
     k="VERDICT",
     t="Scan could not complete",
     d=""),
   find_title="Findings",
   th_surface="Surface",
   th_value="What was found",
   th_verdict="NIST IR 8547 verdict",
   note_unknown="No verdict issued — not in the public knowledge base.",
   cta_t="This is one endpoint. The estate is the risk.",
   cta_d="A full Post-Quantum Exposure Assessment inventories every authorized scope — certificates, algorithm usage, dependencies — ranked against the same schedule. Fixed fees, published.",
   cta_b="See the assessment offer",
   faq=[
     ("Can I scan any host?", "Only public TLS endpoints (port 443) with plain hostnames. Internal estates, code and key stores need the full assessment — that is by design: this scan is the entry point, not the inventory."),
     ("Is the scan itself safe?", "It performs exactly one TLS handshake — the same handshake every browser visiting your site performs — and reads the certificate your server already publishes. Nothing is stressed, downgraded or attacked."),
     ("What is the difference between the two layers?", "The certificate layer carries your endpoint's identity — the signature algorithm and public key family your CA issued. The key-exchange layer protects each connection's confidentiality today — a hybrid ML-KEM group makes recorded traffic safe against a future quantum computer. A site can carry a quantum-vulnerable RSA certificate while negotiating quantum-safe key exchange, or the reverse: the scan reports both, because attackers and regulators will look at both."),
     ("Why did my scan say quantum-vulnerable?", "Because the certificate chain uses RSA or ECDSA — as almost every certificate issued today does. NIST IR 8547 deprecates these algorithms after 2030 regardless of key size; the finding is expected for the public web in 2026, which is precisely why estates need an inventory now."),
     ("Do you store scan results?", "No. The scan function computes the result in memory and returns it; nothing is written to disk or logs, and no account is required."),
   ],
 ),
 "fr": dict(
   eyebrow="Scan gratuit — sans inscription",
   title="Scan TLS post-quantique",
   claim="Entrez un nom d'hôte. Une poignée de main par couche, les propriétés publiées uniquement — où votre point de terminaison se situe au regard du calendrier NIST IR 8547, sur la couche identité comme sur la couche transport.",
   intro="Le rapport NIST IR 8547 (final, octobre 2026) déprécie tous les algorithmes à clé publique vulnérables au quantique après 2030 et les interdit après 2035 — quelle que soit la taille de clé. La plupart des équipes ne peuvent pas lister où se trouvent RSA et l'ECC dans leur propre parc. Ce scan répond à la première question pour un point de terminaison accessible depuis Internet : l'algorithme de signature de votre certificat, la famille et la taille de sa clé publique, la suite cryptographique négociée et la version TLS — chacun classé au regard du calendrier publié. Un point de terminaison peut être post-quantique sur une couche et exposé sur l'autre ; la paire est ce qu'un lecteur de votre trafic voit réellement.",
   legal="Ce que c'est et ce que ce n'est pas : une poignée de main TLS par couche vers le nom d'hôte que vous entrez, lisant les propriétés publiées que votre point de terminaison annonce déjà. Aucun sondage, aucun test d'implémentations, aucune tentative de casser, éprouver ou affaiblir un mécanisme cryptographique — cette frontière est celle de la charte de toute la branche. Le scan envoie votre nom d'hôte à notre fonction de scan et rien d'autre ; les résultats ne sont ni stockés, ni journalisés, ni conservés.",
   form_host_label="Nom d'hôte à scanner",
   form_placeholder="exemple.com",
   form_button="Scanner cet hôte",
   form_running="Scan en cours…",
   form_note="Points de terminaison TLS publics uniquement (port 443). Noms d'hôte simples — les noms internationalisés ne sont pas acceptés.",
   err_empty="Entrez d'abord un nom d'hôte.",
   err_invalid="Cela ne ressemble pas à un nom d'hôte public simple — lettres, chiffres, points et tirets uniquement.",
   err_network="La fonction de scan n'a pas pu joindre cet hôte.",
   err_dns="Nom d'hôte irrésolvable — vérifiez l'orthographe.",
   err_timeout="Aucune réponse TLS en 8 secondes.",
   err_refused="Connexion refusée sur le port 443.",
   err_generic="Échec du scan : ",
   res_title="Résultat du scan",
   res_for="pour",
   res_at="scanné",
   res_ms="ms",
   res_verdict_quantum=dict(
     k="VERDICT",
     t="Cryptographie à clé publique vulnérable au quantique en usage",
     d="Le certificat sur ce point de terminaison porte des mécanismes à clé publique que le NIST IR 8547 déprécie après 2030 et interdit après 2035. « Moissonner maintenant, déchiffrer plus tard » s'applique à toute poignée de main enregistrée dès aujourd'hui."),
   res_verdict_clean=dict(
     k="VERDICT",
     t="Aucun constat vulnérable au quantique sur cette surface",
     d="Pour le seul point de terminaison scanné, aucun constat vulnérable au quantique n'a été identifié sur l'une ou l'autre couche (certificat ou échange de clés). C'est une surface, pas un parc — code, clés SSH, services internes et chaîne d'autorité peuvent encore porter RSA/ECC."),
   res_verdict_error=dict(
     k="VERDICT",
     t="Le scan n'a pas pu aboutir",
     d=""),
   find_title="Constats",
   th_surface="Surface",
   th_value="Ce qui a été trouvé",
   th_verdict="Verdict NIST IR 8547",
   note_unknown="Aucun verdict émis — absent de la base de connaissances publique.",
   cta_t="C'est un point de terminaison. Le parc, c'est le risque.",
   cta_d="Une Évaluation d'exposition post-quantique complète inventorie chaque périmètre autorisé — certificats, usages d'algorithmes, dépendances — classés au regard du même calendrier. Tarifs fixes, publiés.",
   cta_b="Voir l'offre d'évaluation",
   faq=[
     ("Puis-je scanner n'importe quel hôte ?", "Uniquement des points de terminaison TLS publics (port 443) avec des noms simples. Parcs internes, code et dépôts de clés relèvent de l'évaluation complète — c'est délibéré : ce scan est le point d'entrée, pas l'inventaire."),
     ("Le scan est-il sûr ?", "Il effectue exactement une poignée de main TLS — la même que celle de tout navigateur visitant votre site — et lit le certificat que votre serveur publie déjà. Rien n'est éprouvé, rétrogradé ni attaqué."),
     ("Quelle différence entre les deux couches ?", "La couche certificat porte l'identité de votre point de terminaison — l'algorithme de signature et la famille de clé publique émis par votre autorité. La couche d'échange de clés protège la confidentialité de chaque connexion dès aujourd'hui — un groupe hybride ML-KEM met le trafic enregistré à l'abri d'un futur ordinateur quantique. Un site peut porter un certificat RSA vulnérable au quantique tout en négociant un échange de clés quantique-sûr, ou l'inverse : le scan rapporte les deux, car attaquants et régulateurs regarderont les deux."),
     ("Pourquoi mon scan dit-il vulnérable au quantique ?", "Parce que la chaîne de certificats utilise RSA ou ECDSA — comme presque tous les certificats émis aujourd'hui. Le NIST IR 8547 déprécie ces algorithmes après 2030 indépendamment de la taille de clé ; le constat est attendu pour le web public en 2026, ce qui est précisément pourquoi les parcs ont besoin d'un inventaire maintenant."),
     ("Conservez-vous les résultats des scans ?", "Non. La fonction de scan calcule le résultat en mémoire et le renvoie ; rien n'est écrit sur disque ni journalisé, et aucun compte n'est requis."),
   ],
 ),
}
