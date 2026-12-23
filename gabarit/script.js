%%CALCULS%%
{
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const memoire = {
    lire(cle, defaut) { try { const v = localStorage.getItem('guide-' + cle); return v === null ? defaut : JSON.parse(v); } catch { return defaut; } },
    ecrire(cle, v) { try { localStorage.setItem('guide-' + cle, JSON.stringify(v)); } catch { /* navigation privée */ } },
  };
  const argent = (n, d = 2) => n.toLocaleString('⟦fr-CA|en-CA⟧', { style: 'currency', currency: 'CAD', minimumFractionDigits: d, maximumFractionDigits: d });
  const pct = (n, min = 0) => n.toLocaleString('⟦fr-CA|en-CA⟧', { minimumFractionDigits: min, maximumFractionDigits: 1 }) + '⟦\u00a0%|%⟧';
  const jour = d => d.toLocaleDateString('⟦fr-CA|en-CA⟧', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  const el = (nom, attrs = {}, ...enfants) => { const e = document.createElement(nom); Object.assign(e, attrs); if (attrs.textContent) e.textContent = attrs.textContent.replace(/'/g, '\u2019'); e.append(...enfants); return e; };

  /* Sommaire : chapitre en cours, avancement, menu mobile */
  const chapitres = $$('.accueil,.chapitre'), nav = $('#sommaire'), avance = $('#avance'), boutonMenu = $('#menu');
  let courant = null, attente = false;
  const suivre = () => {
    attente = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    avance.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`;
    const ici = chapitres.filter(c => c.getBoundingClientRect().top < 200).pop();
    if (ici === courant) return;
    courant = ici;
    $$('.ici', nav).forEach(x => x.classList.remove('ici'));
    const li = ici && $(`[data-ch="${ici.id}"]`, nav);
    if (!li) return;
    li.classList.add('ici');
    if (nav.scrollHeight > nav.clientHeight) nav.scrollTop = li.offsetTop - 90;
  };
  addEventListener('scroll', () => { if (!attente) { attente = true; requestAnimationFrame(suivre); } }, { passive: true });
  addEventListener('resize', suivre);
  suivre();
  const menu = ouvert => { document.body.classList.toggle('menu-ouvert', ouvert); boutonMenu.setAttribute('aria-expanded', ouvert); boutonMenu.textContent = ouvert ? '⟦Fermer|Close⟧' : '⟦Sommaire|Contents⟧'; };
  boutonMenu.onclick = () => menu(!document.body.classList.contains('menu-ouvert'));
  nav.addEventListener('click', e => { if (e.target.closest('a')) menu(false); });
  $('#imprimer').onclick = () => print();

  /* Changer de langue sans perdre sa place : #ch10~3 = 3e partie du chapitre 10 */
  for (const a of $$('a.langue')) a.addEventListener('click', () => {
    if (!courant) return;
    const passees = $$('h3[id]', courant).filter(h => h.getBoundingClientRect().top < 200).length;
    a.hash = courant.id + (passees ? '~' + passees : '');
  });
  const repere = /^#(ch\d\d)~(\d+)$/.exec(location.hash);
  if (repere) { const h = $$(`#${repere[1]} h3[id]`)[repere[2] - 1]; location.replace('#' + (h ? h.id : repere[1])); }

  /* Recherche : chaque partie de chapitre est une fiche */
  const q = $('#q'), boite = $('#resultats');
  const plat = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\u2019']/g, ' ').toLowerCase();
  let fiches = null;
  const indexer = () => {
    fiches = [];
    for (const c of chapitres) {
      const titre = $('h2', c).textContent;
      let f = { id: c.id, titre, chapitre: '', texte: $('.amorce', c)?.textContent ?? '' };
      fiches.push(f);
      for (const n of $('.corps', c).children) {
        if (n.tagName === 'H3') { f = { id: n.id, titre: n.firstChild.textContent, chapitre: titre, texte: '' }; fiches.push(f); }
        else f.texte += ' ' + n.textContent;
      }
    }
    for (const f of fiches) { f.texte = f.texte.replace(/\s+/g, ' ').trim(); f.pt = plat(f.titre); f.px = plat(f.texte); }
  };
  const chercher = () => {
    const mots = plat(q.value).split(/\s+/).filter(m => m.length > 1);
    boite.hidden = !mots.length;
    if (!mots.length) return;
    if (!fiches) indexer();
    const trouve = fiches.map(f => {
      let s = 0;
      for (const m of mots) { const a = f.pt.includes(m), b = f.px.split(m).length - 1; if (!a && !b) return null; s += (a ? 25 : 0) + Math.min(b, 8); }
      return { f, s };
    }).filter(Boolean).sort((a, b) => b.s - a.s).slice(0, 12);
    boite.replaceChildren(...(trouve.length ? trouve.map(({ f }) => {
      const i = Math.max(0, f.px.indexOf(mots[0])), debut = Math.max(0, i - 60), extrait = f.texte.slice(debut, i + 130);
      const p = plat(extrait).indexOf(mots[0]), s = el('span');
      s.append(debut ? '…' : '');
      if (p >= 0) s.append(extrait.slice(0, p), el('mark', { textContent: extrait.slice(p, p + mots[0].length) }), extrait.slice(p + mots[0].length));
      else s.append(extrait);
      s.append('…');
      return el('a', { href: '#' + f.id }, el('b', { textContent: f.titre }), ...(f.chapitre ? [el('span', { textContent: f.chapitre })] : []), s);
    }) : [el('p', { textContent: '⟦Rien trouvé. Essayez un seul mot, comme « caution » ou « retenue ».|Nothing found. Try a single word, such as “security” or “holdback”.⟧' })]));
  };
  q.addEventListener('input', chercher);
  q.addEventListener('focus', () => { if (q.value) chercher(); });
  $('#recherche').addEventListener('submit', e => { e.preventDefault(); $('a', boite)?.click(); });
  boite.addEventListener('click', e => { if (e.target.closest('a')) boite.hidden = true; });
  document.addEventListener('click', e => { if (!e.target.closest('#recherche')) boite.hidden = true; });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { boite.hidden = true; menu(false); }
    if (e.key === '/' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
    if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && !boite.hidden && e.target.closest('#recherche')) {
      e.preventDefault();
      const l = $$('a', boite), i = l.indexOf(document.activeElement) + (e.key === 'ArrowDown' ? 1 : -1);
      (l[i] ?? q).focus();
    }
  });

  /* Listes à cocher, retenues sur cet appareil */
  const coches = new Set(memoire.lire('cases', []));
  for (const ul of $$('.cases')) {
    const boites = $$('input', ul), compte = el('span'), barre = el('i'), raz = el('button', { type: 'button', textContent: '⟦Tout décocher|Clear all⟧' });
    const maj = () => {
      const n = boites.filter(b => b.checked).length;
      compte.textContent = `${n} ⟦de|of⟧ ${boites.length}`; barre.style.width = n / boites.length * 100 + '%'; raz.hidden = !n;
    };
    for (const b of boites) {
      b.checked = coches.has(b.id);
      b.addEventListener('change', () => { b.checked ? coches.add(b.id) : coches.delete(b.id); memoire.ecrire('cases', [...coches]); maj(); });
    }
    raz.onclick = () => { for (const b of boites) { b.checked = false; coches.delete(b.id); } memoire.ecrire('cases', [...coches]); maj(); };
    const jauge = el('span', { className: 'jauge' }, barre);
    ul.prepend(el('li', { className: 'suivi' }, compte, jauge, raz));
    maj();
  }

  /* Copier un modèle */
  for (const b of $$('.copier')) b.onclick = async () => {
    const cible = document.getElementById(b.dataset.cible), avant = b.textContent;
    try { await navigator.clipboard.writeText(cible.innerText); b.textContent = '⟦Copié|Copied⟧'; }
    catch { getSelection().selectAllChildren(cible); b.textContent = '⟦Sélectionné : faites Ctrl+C|Selected: press Ctrl+C⟧'; }
    setTimeout(() => { b.textContent = avant; }, 2200);
  };

  /* Calculateurs */
  const ligne = (a, b, total) => { const tr = el('tr', {}, el('td', { textContent: a }), el('td', { textContent: b, className: 'num' })); if (total) tr.className = 'total'; return tr; };
  const tableau = lignes => el('table', {}, el('tbody', {}, ...lignes));
  const gros = t => el('p', { className: 'gros', textContent: t });
  const note = t => el('p', { className: 'note', textContent: t });
  const rendus = {
    licence(v) {
      const r = calculs.licence(v);
      return [gros(argent(r.total)), el('p', { textContent: '⟦à prévoir pour obtenir la licence|to plan for before you get the licence⟧' }), tableau(r.lignes.map(l => ligne(l[0], argent(l[1])))),
        note(`⟦Ensuite, le maintien annuel coûte|After that, the annual fee to keep the licence is⟧ ${argent(r.maintien)}.` + (r.prioriteRefusee ? ` ⟦Le traitement prioritaire n'est pas offert avec un examen ou un dossier professionnel : il n'est pas compté.|Priority processing is not available with an exam or a professional file, so it is not included.⟧` : ''))];
    },
    taux(v) {
      const r = calculs.taux(v);
      if (!isFinite(r.prix) || r.prix <= 0) return [note('⟦Vérifiez les pourcentages : ils doivent être sous 100.|Check the percentages: they must be below 100.⟧')];
      return [gros(argent(r.prix) + ' / h'), el('p', { textContent: `⟦à facturer, avant taxes. Votre coût de revient est de ${argent(r.revient)} l'heure.|to bill, before taxes. Your break-even cost is ${argent(r.revient)} per hour.⟧` }),
        tableau(r.parts.map(p => ligne(p[0], argent(p[1]))))];
    },
    marge(v) {
      const r = calculs.marge(v);
      if (!isFinite(r.prix) || r.prix < 0) return [note('⟦La marge doit être sous 100 %.|The margin must be below 100%.⟧')];
      return [gros(argent(r.prix, 0)), el('p', { textContent: `⟦prix de vente avant taxes, dont ${argent(r.profit, 0)} de marge. La majoration à appliquer au coût est de ${pct(r.majoration)}.|selling price before taxes, including a margin of ${argent(r.profit, 0)}. The markup to apply to your cost is ${pct(r.majoration)}.⟧` }),
        note(`⟦Si vous ajoutez seulement ${pct(v.marge)} au coût, vous vendez ${argent(r.siMajoration, 0)} et il vous manque ${argent(r.prix - r.siMajoration, 0)}.|If you only add ${pct(v.marge)} to your cost, you sell at ${argent(r.siMajoration, 0)} and end up ${argent(r.prix - r.siMajoration, 0)} short.⟧`)];
    },
    seuil(v) {
      const r = calculs.seuil(v);
      if (!isFinite(r.ventes)) return [note('⟦Entrez une marge brute au-dessus de 0 %.|Enter a gross margin above 0%.⟧')];
      return [gros(argent(r.ventes, 0)), el('p', { textContent: `⟦de ventes par année pour couvrir vos frais fixes, soit ${argent(r.parMois, 0)} par mois.|in yearly sales to cover your fixed costs, or ${argent(r.parMois, 0)} per month.⟧` }),
        ...(isFinite(r.contrats) ? [el('p', { textContent: `⟦C'est ${Math.ceil(r.contrats - 1e-9)} contrats de ${argent(v.contrat, 0)}. Le profit commence après.|That is ${Math.ceil(r.contrats - 1e-9)} contracts of ${argent(v.contrat, 0)}. Profit starts after that.⟧` })] : [])];
    },
    maison(v) {
      if (!v.cout) return [note('⟦Entrez le coût direct de la maison.|Enter the direct cost of the house.⟧')];
      return [tableau([...calculs.maison(v).map(l => ligne(`${l.nom} (${pct(l.part, 1)})`, argent(l.montant, 0))), ligne('⟦Coût direct|Direct cost⟧', argent(v.cout, 0), true)]),
        note('⟦Montants arrondis à la centaine de dollars.|Amounts rounded to the nearest hundred dollars.⟧' + (v.puits ? '' : ` ⟦Ajoutez le branchement à l'aqueduc et à l'égout : il n'est pas compté.|Add the connection to the water main and sewer: it is not included.⟧`))];
    },
    hypotheque(v) {
      if (!v.fin) return [note('⟦Entrez la date de fin des travaux.|Enter the date the work ended.⟧')];
      const r = calculs.hypotheque(v);
      return [tableau([ligne('⟦Alerte interne : appelez votre avocat ou votre notaire|Internal alert: call your lawyer or notary⟧', jour(r.alerte)), ligne(`⟦Dernier jour pour publier l'avis d'hypothèque légale (30 jours)|Last day to register the notice of legal hypothec (30 days)⟧`, jour(r.avis), true), ligne(`⟦Dernier jour pour publier l'action ou le préavis d'exercice (6 mois)|Last day to register the court action or the prior notice (6 months)⟧`, jour(r.extinction), true)]),
        note('⟦Calcul à titre indicatif. La date de fin des travaux est souvent contestée : agissez bien avant la limite et faites valider vos dates par un avocat ou un notaire.|For guidance only. The date the work ended is often disputed: act well before the limit and have a lawyer or notary confirm your dates.⟧')];
    },
  };
  for (const f of $$('form[data-calcul]')) {
    const nom = f.dataset.calcul, sortie = $('output', f.parentElement), champs = $$('input,select', f), garde = memoire.lire('calcul-' + nom, {});
    for (const c of champs) if (c.name in garde) { if (c.type === 'checkbox') c.checked = garde[c.name]; else c.value = garde[c.name]; }
    const maj = () => {
      const v = {}, brut = {};
      for (const c of champs) {
        brut[c.name] = c.type === 'checkbox' ? c.checked : c.value;
        v[c.name] = c.type === 'checkbox' ? c.checked : c.type === 'number' ? Math.max(0, Number(c.value) || 0) : c.value;
      }
      sortie.replaceChildren(...rendus[nom](v));
      return brut;
    };
    f.addEventListener('input', () => memoire.ecrire('calcul-' + nom, maj()));
    f.addEventListener('submit', e => e.preventDefault());
    maj();
  }

  /* À l'impression, tout s'ouvre */
  addEventListener('beforeprint', () => $$('details').forEach(d => { d.open = true; }));
}
