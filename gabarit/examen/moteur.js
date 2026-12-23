// Tirage et correction du pré-examen. Aucun accès à la page : outils/tester_examen.mjs l'essaie tel quel.
// Une question : { id, b: banque, m: matière, q: énoncé, c: [4 choix], r: rang de la bonne réponse, f: 1 si l'ordre des choix est fixe }
const Moteur = (() => {
  const PASSAGE = 0.6; // note de passage de la RBQ

  const melanger = (liste, hasard = Math.random) => {
    const a = [...liste];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(hasard() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };

  // Partage n places selon des poids. Les places qui restent vont aux plus grandes fractions, au hasard en cas d'égalité.
  const repartir = (n, poids, hasard = Math.random) => {
    const total = poids.reduce((s, p) => s + p, 0);
    const ideal = poids.map(p => n * p / total), parts = ideal.map(Math.floor);
    const reste = n - parts.reduce((s, p) => s + p, 0);
    melanger(poids.map((_, i) => i), hasard)
      .sort((i, j) => (ideal[j] - parts[j]) - (ideal[i] - parts[i]))
      .slice(0, reste).forEach(i => parts[i]++);
    return parts;
  };

  // Même nombre de questions par banque, puis par matière selon son importance. Les questions les moins vues passent en premier.
  const tirer = (questions, banques, n, vus = {}, hasard = Math.random) => {
    const choisies = [];
    repartir(n, banques.map(() => 1), hasard).forEach((places, k) => {
      const banque = questions.filter(q => q.b === banques[k]);
      const matieres = [...new Set(banque.map(q => q.m))].map(m => banque.filter(q => q.m === m));
      repartir(Math.min(places, banque.length), matieres.map(l => l.length), hasard).forEach((nb, i) => {
        choisies.push(...melanger(matieres[i], hasard).sort((x, y) => (vus[x.id] || 0) - (vus[y.id] || 0)).slice(0, nb));
      });
    });
    return melanger(choisies, hasard);
  };

  const ordre = (q, hasard = Math.random) => (q.f ? [0, 1, 2, 3] : melanger([0, 1, 2, 3], hasard));

  // reponses[i] : rang du choix donné, ou -1. Une question sans réponse compte comme une erreur.
  const noter = (questions, reponses) => {
    const vide = () => ({ bonnes: 0, total: 0 }), banques = {}, matieres = {}, tout = vide();
    questions.forEach((q, i) => {
      const bon = reponses[i] === q.r ? 1 : 0;
      for (const t of [tout, banques[q.b] ??= vide(), matieres[q.m] ??= vide()]) { t.bonnes += bon; t.total++; }
    });
    return { ...tout, pourcent: Math.floor(100 * tout.bonnes / tout.total + 1e-9), reussi: tout.bonnes / tout.total >= PASSAGE, banques, matieres };
  };

  return { PASSAGE, melanger, repartir, tirer, ordre, noter };
})();
