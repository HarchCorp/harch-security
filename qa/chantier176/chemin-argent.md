# Chantier 176.2 — la vérification du chemin de l'argent, bout en bout

## Le pourquoi

Les trois chantiers du livrable (174 la sévérité, 175 les lentilles, 176 le
rapport) convergent tous vers un seul endpoint : le formulaire de /demo#book
→ `/api/lead`. Le relais avait été testé au 114 — avant la restructure
d'URL du 171 et soixante commits de remous. Le chemin de conversion devait
être vérifié tel qu'il est servi aujourd'hui.

## Le test réel, contre la production

Soumission POST réelle à https://harchsecurity.tech/api/lead, payload de
test honnêtement étiqueté (`amine@harchcorp.com`, « QA Relay 176 », « Safe
to ignore; no reply needed ») :

- **le chemin heureux : 200 OK** — référence `HR-20261228-27BDTN`,
  storage `logged` (le hold-open honnête : Blob attend le token du
  fondateur), la note de storage le dit mot pour mot au souscripteur ;
- **le honeypot rempli : 400 rejeté** (« Rejected. ») ;
- **le time-trap à 800ms : 400 rejeté** (« Please fill the form like a
  human — try again. ») ;
- **l'email malformé : 400 rejeté** (« Name, a valid work email, and a
  message are required. ») ;
- **le topic hors énuméré : accepté par conception** — ligne 70 du route :
  `ALLOWED_TOPICS.has(topic) ? topic : "question"` — la sanitisation
  coerce, elle ne rejette pas ; les champs d'anti-spam (honeypot,
  time-trap) rejettent, les champs d'énumération (topic, size) sont
  normalisés. Ma sonde attendait un rejet : c'était la sonde qui avait
  tort, pas le code. Le test a créé un second lead (`HR-20261228-4710SB`,
  topic coercé à `question`) — étiqueté QA dans le message.

## La limite connue, consignée et assumée

Pas de rate-limit par IP sur l'endpoint : sur Vercel serverless sans store,
un in-memory rate-limit serait par-instance (illusoire), et le Blob du
fondateur n'est pas encore configuré. Le hold-open loggé est le design du
114 ; les caps (8KB le corps, 500/4000 les champs), le honeypot et le
time-trap tiennent les bots naïfs. Le jour où `BLOB_READ_WRITE_TOKEN`
existe, le filtrage au store devient trivial. Consigné, pas redessiné en
autonome — c'est un arbitrage du fondateur.

## Le verdict

**Le chemin de l'argent tient** : chaque essai du livrable, chaque station
du desk, chaque callout de 176 mène à un formulaire qui répond 200, délivre
une référence, refuse les bots, et dit la vérité sur son stockage.
