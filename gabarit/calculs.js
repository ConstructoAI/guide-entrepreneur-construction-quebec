/* Calculs du guide : fonctions pures, vérifiées par outils/tester.mjs */
const calculs = {
  /* Tarifs de la RBQ au 1er janvier 2027 (indexés chaque 1er janvier) */
  tarifs: { generale: 1325.28, specialisee: 871.5, epreuve: 108.01, dossier: 900.3, priorite: 417.74, maintienG: 1015.55, maintienS: 561.77 },

  licence({ type = 'generale', examens = 0, formations = 0, dossiers = 0, priorite = false, caution = 0 }) {
    const t = this.tarifs, permis = !examens && !dossiers;
    const s = n => (n > 1 ? 's' : '');
    const lignes = [
      [type === 'generale' ? '⟦Droits et frais, licence générale|Fees, general licence⟧' : '⟦Droits et frais, licence spécialisée|Fees, specialized licence⟧', t[type]],
      [`${examens} ⟦examen|exam⟧${s(examens)}`, examens * t.epreuve],
      [`${formations} ⟦formation${s(formations)} à faire reconnaître|training course${s(formations)} to have recognized⟧`, formations * t.epreuve],
      [`${dossiers} ⟦dossier${s(dossiers)} professionnel${s(dossiers)}|professional file${s(dossiers)}⟧`, dossiers * t.dossier],
      ['⟦Traitement prioritaire|Priority processing⟧', priorite && permis ? t.priorite : 0],
      ['⟦Cautionnement, première année|Licence security, first year⟧', caution],
    ].filter((l, i) => i === 0 || l[1] > 0);
    return { lignes, total: lignes.reduce((s, l) => s + l[1], 0), prioriteRefusee: priorite && !permis, maintien: type === 'generale' ? t.maintienG : t.maintienS };
  },

  /* Taux horaire facturable. Les pourcentages arrivent en points (12 = 12 %). */
  taux({ salaire, conges, avantages, charges, improductif, frais, heures, profit }) {
    const paye = salaire * (1 + conges / 100);
    const cotis = paye * charges / 100;
    const heurePayee = paye + cotis + avantages;
    const productive = heurePayee / (1 - improductif / 100);
    const fg = heures > 0 ? frais / heures : 0;
    const revient = productive + fg;
    const prix = revient / (1 - profit / 100);
    return {
      parts: [['⟦Salaire et congés|Wages and vacation pay⟧', paye], [`⟦Cotisations de l'employeur|Employer payroll contributions⟧`, cotis], ['⟦Avantages sociaux|Benefits⟧', avantages], ['⟦Temps payé non facturable|Paid time you cannot bill⟧', productive - heurePayee], ['⟦Frais généraux|Overhead⟧', fg], ['⟦Profit|Profit⟧', prix - revient]],
      revient, prix,
    };
  },

  /* Marge = part du prix de vente. Majoration = ajout au coût. */
  marge({ cout, marge }) {
    const prix = cout / (1 - marge / 100);
    return { prix, profit: prix - cout, majoration: cout ? (prix / cout - 1) * 100 : 0, siMajoration: cout * (1 + marge / 100) };
  },

  seuil({ fixes, brute, contrat }) {
    const ventes = brute > 0 ? fixes / (brute / 100) : Infinity;
    return { ventes, parMois: ventes / 12, contrats: contrat > 0 ? ventes / contrat : Infinity };
  },

  /* Dates locales AAAA-MM-JJ, sans passer par l'heure universelle */
  date(s) { const [a, m, j] = s.split('-').map(Number); return new Date(a, m - 1, j); },
  plusJours(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); },
  plusMois(d, n) {
    const dernier = new Date(d.getFullYear(), d.getMonth() + n + 1, 0).getDate();
    return new Date(d.getFullYear(), d.getMonth() + n, Math.min(d.getDate(), dernier));
  },
  hypotheque({ fin }) {
    const d = this.date(fin);
    return { alerte: this.plusJours(d, 15), avis: this.plusJours(d, 30), extinction: this.plusMois(d, 6) };
  },
};
if (typeof module !== 'undefined') module.exports = calculs;
