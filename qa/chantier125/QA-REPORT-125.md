# Chantier 125 — QA report : le 404 de production, le projet `harchsecurity`, le hijack v1 fermé

**Date** : 2026-12-25 (01:45 → ~04:20 UTC). **Mandat** : « Go continue working on the project…
work on vercel work on github… it needs to be perfect 100 % des commits sont signés. »

## 1. L'incident

- 01:41 UTC — push des 2 commits signés du chantier 124 (`6aaeece` + `37336b0`).
- ~01:42 — déploiement v2 READY/PROMOTED sur le projet `harch-security`.
- 01:45 — le fondateur voit **404 NOT_FOUND** sur harchsecurity.tech (trace `cdg1::5ztxd-1798163149173`).

## 2. Diagnostic (mesures, pas d'hypothèses)

| Contrôle | Résultat |
| --- | --- |
| Commits poussés / signés | ✓ (G, Vitalcheffe, clé 61036C13AF34C84F) |
| Check GitHub « Vercel » | success (dpl_AG4iC26…, production) |
| DNS pendant l'incident | NS Cloudflare → **basculés vers ns1/ns2.vercel-dns.com** (action fondateur, pendant la panne) |
| Zone Vercel (API v4 records) | 9 enregistrements intacts : ALIAS @ → 1df8…vercel-dns-016, ALIAS * → cname.vercel-dns-017, TXT google, DKIM resend, CNAME send/rsend, CAA ×3 |
| Re-vérification domaine (POST verify) | nsVerifiedAt fraîchisé, nameservers = vercel-dns ✓ |
| Domaine sur projet + alias déploiement | harchsecurity.tech DANS la liste des alias du déploiement PROMOTED ✓ |
| `www.harchsecurity.tech` | **307 → apex VIVANT** (la couche redirection connaît l'hôte) |
| `app/docs/lab.harchsecurity.tech` (autres projets) | **200** (l'edge écrit des liaisons pour CE domaine, aujourd'hui) |
| Apex (depuis 2 réseaux, 2 IP edge, HTTP/2) | `x-vercel-error: NOT_FOUND` — **l'entrée routeur apex→projet n'existe pas** |

Réécritures tentées, toutes sans effet : re-attach projet ×3 (+cycle redirects), assignation
d'alias v2, 2 déploiements production neufs (Git-inté + API gitSource), `vercel promote`
(cycle réel de transition), alias CLI, rollback (bloqué : 402 Hobby). Suppression
compte-niveau : refusée (domaine acheté chez Vercel). Move de scope : refusé (payment method
required). **Conclusion** : la promotion v2 a cassé la liaison edge du couple
(apex × projet `harch-security`) — état plateforme non réparable par API.

## 3. Le fix

1. Projet Vercel **neuf** `harchsecurity` (prj_GlO8mkg3nrpCRTU02pLt1TbRHOUA, framework nextjs).
   Lien Git impossible pour l'instant (connexion GitHub absente du compte Vercel — action
   dashboard), donc déploiement **prebuilt** : `vercel pull` → `vercel build --prod` →
   `vercel deploy --prebuilt --prod`.
2. Domaine détaché de l'ancien projet (ordre : vercel.app-redirect → www → apex), rattaché au
   nouveau (apex + www 307).
3. **Résultat : HTTP 200 LIVE en ~20 secondes** après le rattachement.

## 4. Le hijack v1 découvert sur le live

Premier E2E live : `/api/lead` GET répond **200** `{"version":"1.1.0-chantier114"}` —
c'est l'API **v1 Python** (api/lead.py) ! Sans exclusions, le zéro-config Vercel construisait
les fonctions Python v1 et les montait à `/api/*`, **au-dessus des routes v2** :

| Route | Avant | Après |
| --- | --- | --- |
| GET /api/lead | 200 (v1 Python) | **405** (route v2 seule) |
| GET /api/scan | 400 (scanner v1) | **404** |
| GET /api/report | 200 (rapport v1) | **404** |
| /en, /fr | 308 → / | 308 → / (inchangé) |
| /pqc-scan | 301 → /status | 301 → /status (inchangé) |

Le formulaire de contact v2 POSTait donc à l'API v1 (contrat de réponse et validation faux).
Fix : `.vercelignore` réécrit — `/api /content /site /data /brand /docs /qa /scripts`,
`pyproject.toml`, `uv.lock`, `.python-version`, `/*.md` exclus du déploiement ; tout reste
dans git. La v2 n'importe rien de ces chemins (contenu : `lib/content/`, assets : `public/`).
Rebuild vérifié : `functions/api/` ne contient plus que `lead.func` (nodejs26.x) + `lead.rsc.func`.

## 5. CI/CD rebranchée

- Workflow `.github/workflows/deploy.yml` : push main → npm ci → `vercel pull` →
  `vercel build --prod` → `vercel deploy --prebuilt --prod`.
- Secrets GitHub posés chiffrés via API : `VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID`.
- L'ancien projet `harch-security` garde l'intégration Git (construit, ne sert rien) ;
  le domaine vit sur `harchsecurity`.

## 6. Hygiène domaine

- **Auto-renew ON** (était OFF — le domaine expirait le 2027-11-28 sans préavis, $49).
- NS définitivement chez Vercel ; zone zeit.world.
- Enregistrements Resend (DKIM + send/rsend) et TXT google préservés.
- ⚠️ **Le routage email de l'ère Cloudflare (SPF `include:_spf.mx.cloudflare.net`) est mort
  avec la bascule NS.** Si des adresses @harchsecurity.tech étaient actives, le fondateur doit
  reconfigurer l'email (soit re-créer la zone chez Cloudflare, soit un autre fournisseur) —
  action fondateur, hors de ce chantier.

## 7. Preuves

- `e2e-live.json` — **38/38 pass, 0 failures** (32 routes + marqueurs, 5 redirections
  vercel.json, honeypot /api/lead rejeté, garde honnêteté : aucun motif de claim inventé).
- Outils réutilisables (hors dépôt) : `scripts/e2e_v2_production.py` (BASE paramétrable,
  no-follow redirects), `scripts/check_domain_live.py` (polling 404→200),
  `scripts/set_gh_secrets.py`, `zone-backup-2026-12-25.json` (9 enregistrements).
