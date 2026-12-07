// Chantier 67 — analyse visuelle des captures « avant » (VLM, batch).
// Chaque capture reçoit le même prompt structuré ; réponses cumulées
// dans qa/chantier67/vlm-analysis.json pour la synthèse du rapport.
import ZAI from 'z-ai-web-dev-sdk';
import fs from 'fs';

const PROMPT = `Tu es auditeur UX/UI senior pour une société de cybersécurité post-quantique (Harch Security, site bilingue EN/FR, thème sombre par défaut). Analyse cette capture pleine page selon EXACTEMENT cette grille, en français, de manière concise et factuelle (pas de politesses) :
1. PREMIÈRE IMPRESSION (2 phrases max) : que communique la page en 5 secondes ?
2. HIÉRARCHIE : le regard est-il guidé ? quel élément domine ? y a-t-il trop d'éléments de même poids visuel ?
3. DENSITÉ/ESPACE : aération, risques de « mur de texte », sections trop vides ou trop chargées ?
4. TYPOGRAPHIE : lisibilité, contrastes de tailles, cohérence apparente des titres/sous-titres.
5. COULEUR/AMBANCE : le thème sombre est-il maîtrisé ? zones grisâtres/ternes ? accents bien utilisés ?
6. COMPOSITION : grilles, alignements, symétries/ruptures volontaires, éléments flottants ou mal ancrés.
7. CTA/APPELS À L'ACTION : visibilité, position, répétition, concurrence entre CTA.
8. DÉFAUTS PRÉCIS : liste de 3 à 6 anomalies concrètes et localisées (ex. « carte X : padding hétérogène »).
9. NOTE /10 (expérience visuelle globale, pas la technique) + le PLUS gros levier d'amélioration.`;

async function main() {
  const zai = await ZAI.create();
  const dir = 'qa/chantier67/avant/read';
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.jpg')).sort();
  const out = {};
  for (const f of files) {
    const b64 = fs.readFileSync(`${dir}/${f}`).toString('base64');
    try {
      const r = await zai.chat.completions.createVision({
        messages: [{ role: 'user', content: [
          { type: 'text', text: PROMPT },
          { type: 'image_url', image_url: { url: `data:image/jpeg;base64,${b64}` } },
        ]}],
        thinking: { type: 'disabled' },
      });
      out[f.replace('.jpg', '')] = r.choices[0]?.message?.content || '(vide)';
      console.log('analysé :', f);
    } catch (e) {
      out[f.replace('.jpg', '')] = 'ERREUR: ' + String(e).slice(0, 120);
      console.log('erreur  :', f, String(e).slice(0, 80));
    }
  }
  fs.writeFileSync('qa/chantier67/vlm-analysis.json', JSON.stringify(out, null, 1));
  console.log('→ qa/chantier67/vlm-analysis.json (' + Object.keys(out).length + ' analyses)');
}
main();
