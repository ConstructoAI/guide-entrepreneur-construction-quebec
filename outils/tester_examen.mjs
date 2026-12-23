// Essaie le tirage et la correction du pré-examen, puis les données des deux pages.  node outils/tester_examen.mjs
import { readFileSync, existsSync } from 'node:fs';
const racine = new URL('../', import.meta.url), lire = f => readFileSync(new URL(f, racine), 'utf8');
const Moteur = new Function(lire('gabarit/examen/moteur.js') + '\nreturn Moteur;')();
let essais = 0, echecs = 0;
const verifier = (nom, vrai, detail = '') => { essais++; if (!vrai) { echecs++; console.log(`ÉCHEC ${nom} ${detail}`); } };

const M = JSON.parse(lire('contenu/examen/matieres.json')), B = Object.keys(M), Q = [];
for (const b of B) for (const [t, m] of Object.entries(M[b].themes)) for (let i = 1; i <= m.n; i++) Q.push({ id: `${b}${t}-${i}`, b, m: b + t, r: i % 4, f: i % 5 === 0 ? 1 : 0 });
verifier('banque de 1000', Q.length === 1000, Q.length);

const ensembles = Array.from({ length: 31 }, (_, k) => B.filter((_, i) => (k + 1) >> i & 1)); // toutes les combinaisons de banques
for (const bs of ensembles) for (const n of [50, 100, 200]) for (let k = 0; k < 4; k++) {
  const T = Moteur.tirer(Q, bs, n), nom = `${bs} × ${n}`;
  verifier(nom + ' nombre', T.length === n, T.length);
  verifier(nom + ' sans doublon', new Set(T.map(q => q.id)).size === n);
  verifier(nom + ' banques demandées', T.every(q => bs.includes(q.b)));
  const parBanque = bs.map(b => T.filter(q => q.b === b).length);
  verifier(nom + ' banques égales', Math.max(...parBanque) - Math.min(...parBanque) <= 1, parBanque);
  for (const b of bs) for (const [t, m] of Object.entries(M[b].themes)) {
    const voulu = T.filter(q => q.b === b).length * m.n / 200, eu = T.filter(q => q.m === b + t).length;
    verifier(nom + ' matière ' + b + t, Math.abs(eu - voulu) < 1, `${eu} au lieu de ${voulu}`);
  }
}
// quatre examens de 50 questions dans une même banque : aucune question revue avant d'avoir tout vu
for (const b of B) {
  const vus = {};
  for (let k = 0; k < 4; k++) for (const q of Moteur.tirer(Q, [b], 50, vus)) vus[q.id] = (vus[q.id] || 0) + 1;
  verifier(b + ' questions nouvelles en premier', Object.values(vus).filter(v => v > 1).length <= 12, `${Object.values(vus).filter(v => v > 1).length} répétées`);
}
// le hasard : chaque question sort à peu près aussi souvent, et chaque rang de réponse aussi
const sorties = {}, rangs = [0, 0, 0, 0];
for (let k = 0; k < 1500; k++) for (const q of Moteur.tirer(Q, B, 50)) { sorties[q.id] = (sorties[q.id] || 0) + 1; if (!q.f) rangs[Moteur.ordre(q).indexOf(q.r)]++; }
verifier('toutes les questions sortent', Object.keys(sorties).length === 1000, Object.keys(sorties).length);
verifier('rangs de réponse équilibrés', Math.max(...rangs) / Math.min(...rangs) < 1.05, rangs);
verifier('ordre fixe respecté', Moteur.ordre({ f: 1 }).join() === '0,1,2,3');
// la note
const T = Moteur.tirer(Q, B, 100), juste = T.map(q => q.r), moitie = T.map((q, i) => (i < 60 ? q.r : (q.r + 1) % 4)), limite = T.map((q, i) => (i < 59 ? q.r : -1));
verifier('note de 100 %', Moteur.noter(T, juste).pourcent === 100);
verifier('60 % : réussi', Moteur.noter(T, moitie).reussi && Moteur.noter(T, moitie).pourcent === 60);
verifier('59 % : échec', !Moteur.noter(T, limite).reussi && Moteur.noter(T, limite).pourcent === 59);
verifier('note par banque', Object.values(Moteur.noter(T, juste).banques).every(x => x.bonnes === x.total) && Object.values(Moteur.noter(T, juste).banques).reduce((s, x) => s + x.total, 0) === 100);

// les pages produites
for (const f of ['pre-examen/index.html', 'en/practice-exam/index.html']) {
  if (!existsSync(new URL(f, racine))) { console.log(`${f} : pas encore produite`); continue; }
  const D = JSON.parse(lire(f).match(/<script type="application\/json" id="banque">([\s\S]*?)<\/script>/)[1]);
  verifier(f + ' 1000 questions', D.questions.length === 1000, D.questions.length);
  verifier(f + ' identifiants uniques', new Set(D.questions.map(q => q.id)).size === D.questions.length);
  verifier(f + ' quatre choix, une bonne réponse', D.questions.every(q => q.c.length === 4 && new Set(q.c).size === 4 && q.r >= 0 && q.r < 4 && q.q && q.e));
  for (const n of [50, 100, 200]) verifier(f + ' tirage de ' + n, Moteur.tirer(D.questions, B, n).length === n);
}
console.log(echecs ? `${echecs} échecs sur ${essais}` : `${essais} vérifications, tout passe`);
process.exit(echecs ? 1 : 0);
