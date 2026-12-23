// Vérifie les calculs du guide.  Usage : node outils/tester.mjs
import { createRequire } from 'node:module';
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const ici = dirname(fileURLToPath(import.meta.url)), tmp = mkdtempSync(join(tmpdir(), 'guide-'));
writeFileSync(join(tmp, 'calculs.cjs'), readFileSync(join(ici, '..', 'gabarit', 'calculs.js')));
const c = createRequire(import.meta.url)(join(tmp, 'calculs.cjs'));
rmSync(tmp, { recursive: true });
const proche = (a, b, m) => assert.ok(Math.abs(a - b) < 0.005, `${m} : ${a} au lieu de ${b}`);
const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
let n = 0; const test = (nom, f) => { f(); n++; console.log('ok  ' + nom); };

test('licence générale, 4 examens', () => proche(c.licence({ examens: 4 }).total, 1757.32, 'total'));
test('licence générale, 5 examens', () => proche(c.licence({ examens: 5 }).total, 1865.33, 'total'));
test('prioritaire = tarif officiel (1 743,02 $ et 1 289,24 $)', () => {
  proche(c.licence({ priorite: true }).total, 1743.02, 'générale'); proche(c.licence({ type: 'specialisee', priorite: true }).total, 1289.24, 'spécialisée');
});
test('prioritaire refusé avec un examen', () => { const r = c.licence({ examens: 1, priorite: true }); assert.ok(r.prioriteRefusee); proche(r.total, 1433.29, 'total'); });
test('taux : les parts font le prix', () => {
  const r = c.taux({ salaire: 48, conges: 13, avantages: 12, charges: 20, improductif: 12, frais: 60000, heures: 4500, profit: 10 });
  proche(r.parts.reduce((s, p) => s + p[1], 0), r.prix, 'somme'); proche(r.prix * 0.9, r.revient, 'profit = 10 % du prix');
  proche(r.revient, (48 * 1.13 * 1.2 + 12) / 0.88 + 60000 / 4500, 'revient');
});
test('marge de 25 % = majoration de 33,3 %', () => { const r = c.marge({ cout: 50000, marge: 25 }); proche(r.prix, 66666.6667, 'prix'); proche(r.majoration, 33.3333, 'majoration'); proche(r.siMajoration, 62500, 'erreur'); });
test('seuil : 90 000 $ à 25 % = 360 000 $, 12 contrats de 30 000 $', () => { const r = c.seuil({ fixes: 90000, brute: 25, contrat: 30000 }); proche(r.ventes, 360000, 'ventes'); proche(r.contrats, 12, 'contrats'); });
test('maison neuve : les parts font 100 %, avec ou sans puits', () => {
  for (const puits of [true, false]) {
    const r = c.maison({ cout: 400000, puits });
    assert.equal(r.length, 13); proche(r.reduce((s, l) => s + l.part, 0), 100, 'parts');
    assert.ok(Math.abs(r.reduce((s, l) => s + l.montant, 0) - 400000) <= 650, 'montants');
  }
  const terrain = r => r.find(l => l.nom.includes('Excavation')).part;
  proche(terrain(c.maison({ cout: 1 })), 11.402, 'avec puits'); proche(terrain(c.maison({ cout: 1, puits: false })), (11.402 - 6.483) / (100 - 6.483) * 100, 'sans puits');
});
test('maison neuve : mêmes parts dans le calculateur, la figure et le tableau', () => {
  const lire = (...p) => readFileSync(join(ici, '..', ...p), 'utf8'), fr = v => v.toFixed(1).replace('.', ',') + ' %';
  const figure = lire('gabarit', 'figures', 'maison-neuve.html'), fiche = lire('contenu', 'fr', '09-estimer-et-soumissionner.md');
  for (const l of c.maison({ cout: 1 })) {
    const nom = l.nom.slice(1).split('|')[0];
    assert.ok(figure.includes(`${nom} : ${fr(l.part)}`), `figure : ${nom} ${fr(l.part)}`);
    assert.ok(fiche.includes(`| ${nom} | ${fr(l.part)} |`), `tableau : ${nom} ${fr(l.part)}`);
  }
});
test('hypothèque légale : 30 jours et 6 mois', () => {
  let r = c.hypotheque({ fin: '2027-06-18' }); assert.equal(iso(r.avis), '2027-07-18'); assert.equal(iso(r.extinction), '2027-12-18');
  r = c.hypotheque({ fin: '2027-08-31' }); assert.equal(iso(r.avis), '2027-09-30'); assert.equal(iso(r.extinction), '2028-02-29');
  r = c.hypotheque({ fin: '2027-12-15' }); assert.equal(iso(r.avis), '2028-01-14'); assert.equal(iso(r.extinction), '2028-06-15');
});
console.log(`${n} vérifications réussies`);
