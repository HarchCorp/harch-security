# Activation du pipeline leads — Chantier 114 (dernier kilomètre du revenu)

## Pourquoi ce document existe

Le 2026-12-13, audit du chemin d'argent en production : le formulaire de
contact et la demande de rapport par e-mail fonctionnent, mais
`storage_mode: "logged"` — **chaque lead vivait uniquement dans les logs de
fonctions Vercel que personne ne lit**. Un visiteur remplit le formulaire,
reçoit une référence `HAR-…`… et personne chez Harch n'est notifié. Le
dernier kilomètre du revenu était cassé silencieusement.

Le relais GitHub (Chantier 114, déployé) : quand `GITHUB_LEADS_TOKEN` est
défini, **chaque lead ouvre aussi un ticket privé dans le dépôt
`HarchCorp/harch-security`** → GitHub envoie un e-mail au propriétaire du
dépôt en quelques secondes. Vérifié par 18 tests (`scripts/test_relay_114.py`).

Le relais est **inerte par défaut** : sans la variable d'environnement, aucun
appel réseau, comportement inchangé. Il s'active au moment exact où vous
définissez la variable ci-dessous.

## Activation — 5 minutes

### Étape 1 — créer un jeton dédié (2 min)

1. GitHub → **Settings → Developer settings → Personal access tokens →
   Tokens (classic) → Generate new token**.
2. Note : `harch-leads-relay`. Durée conseillée : 90 jours (renouvelable).
3. Cochez **uniquement** le scope `repo` (accès en écriture aux tickets du
   dépôt privé). Rien d'autre.
4. Copiez le jeton (format `ghp_…` ou `github_pat_…`). Il ne sera plus
   montré ensuite.

> Ce jeton ne sert qu'à ouvrir des tickets. Un jeton dédié, révocable
> indépendamment du jeton git principal, jetable sans casser le push.

### Étape 2 — définir la variable dans Vercel (2 min)

1. Vercel → projet **harch-security** → **Settings → Environment Variables**.
2. Clé : `GITHUB_LEADS_TOKEN` — Valeur : le jeton. Environnements :
   Production + Preview.
3. *(Optionnel)* `GITHUB_LEADS_REPO` = `HarchCorp/harch-security`
   (défaut — ne sert que si un autre dépôt doit recevoir les leads).
4. **Redéploier** (Deployments → … → Redeploy) pour que la fonction charge la
   variable.

### Étape 3 — vérifier les notifications GitHub (1 min)

Vous êtes propriétaire du dépôt → vous « watch » par défaut → GitHub vous
envoie un e-mail pour chaque nouveau ticket. Vérification :
github.com → Settings → Notifications → « Issues » cochés ; et
`HarchCorp/harch-security` → bouton **Watch** = actif.

### Étape 4 — test de bout en bout (1 min)

```bash
curl -s -X POST https://harchsecurity.tech/api/lead \
  -H "Content-Type: application/json" \
  -d '{"name":"Activation Test","email":"VOTRE@EMAIL","company":"Test",
       "sector":"test","topic":"demo","size":"unknown","when":"now",
       "message":"Pipeline activation test — ignore me.",
       "consent":true,"locale":"en","elapsed_ms":9000}'
```

Réponse attendue : `"storage_mode": "github+logged"` (ou
`"blob+github"` si Blob est aussi activé). Dans la minute qui suit : un
ticket **« Lead HAR-… — demo — Test »** apparaît dans le dépôt + un e-mail
arrive. Marquez ce ticket d'essai comme fermé, et le pipeline est vivant.

## Optionnels (même écran Vercel, même logique « fonctionne dès que défini »)

| Variable | Effet quand elle existe | Où la créer |
| --- | --- | --- |
| `BLOB_STORE_ID` | Stockage durable des leads (fichiers `leads/*.json`) en plus du ticket | Vercel → Storage → Blob → Create |
| `REPORT_EMAIL_API_KEY` | Le rapport PDF scan **part aussi par e-mail au visiteur** (auto-réponse instantanée) | Compte Resend → clé API |
| `REPORT_EMAIL_FROM` | Expéditeur de cet e-mail (ex. `reports@harchsecurity.tech` vérifié chez Resend) | Resend → Domains |

Sans Blob : le ticket GitHub + la ligne `[LEAD]` des logs restent la piste
d'audit. Sans Resend : le visiteur garde le PDF téléchargeable, aucun e-mail
n'est envoyé.

## Chaîne de responsabilité (après activation)

1. Lead entrant → ticket GitHub privé + ligne `[LEAD]` dans les logs Vercel
   (audit durable) → e-mail au fondateur en quelques secondes.
2. Répondre au lead sous 24 h en citant sa référence `HAR-…`.
3. Qualification : scan d'un périmètre (gratuit) → offre d'évaluation
   publiée (€1 900 / €4 900 / €12 500) → engagement de migration.
4. Ticket traité → **fermer puis supprimer** le ticket (données personnelles
   traitées selon la politique de confidentialité du site).

## Inventaire des env vars du revenu (état au 2026-12-13, mesuré en production)

| Variable | État mesuré | Conséquence |
| --- | --- | --- |
| `GITHUB_LEADS_TOKEN` | absent → à activer (ci-dessus) | leads visibles seulement dans les logs |
| `BLOB_STORE_ID` | absent | pas de stockage durable |
| `SCAN_TOKEN_SECRET` | **actif** (dérivé automatiquement par Vercel) | scan + PDF + demande de rapport signés |
| `REPORT_EMAIL_API_KEY` | inconnu (visible seulement à l'usage) | e-mail du PDF au visiteur |

`SCAN_TOKEN_SECRET` est dérivé automatiquement — tokens et PDF déjà
fonctionnels en production, vérifié ce jour (scan live de
harchsecurity.tech : TLS 1.3, X25519MLKEM768 négocié, certificat ECDSA
quantum-vulnerable conforme au calendrier NIST IR 8547 rendu par l'API).
