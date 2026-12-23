(() => {
  'use strict';
  const D = JSON.parse(document.getElementById('banque').textContent), parId = new Map(D.questions.map(q => [q.id, q])), BANQUES = Object.keys(D.matieres);
  const CLE = 'preexamen-1', LETTRES = 'ABCD', VUES = ['depart', 'examen', 'bilan'], $ = id => document.getElementById(id);
  const element = (nom, classe, contenu) => { const e = document.createElement(nom); if (classe) e.className = classe; if (contenu !== undefined) e.innerHTML = contenu; return e; };
  const pluriel = (n, un, des) => `${n} ${n > 1 ? des : un}`;

  // Mémoire : { examen, vus, essais }. Les deux langues la partagent.
  const lire = () => { try { return JSON.parse(localStorage.getItem(CLE)) || {}; } catch { return {}; } };
  const M = { vus: {}, essais: [], ...lire() };
  if (M.examen && !M.examen.ids.every(id => parId.has(id))) M.examen = null; // la banque a changé depuis
  const garder = () => { try { localStorage.setItem(CLE, JSON.stringify(M)); } catch { /* navigation privée : on continue sans mémoire */ } };

  let horloge, filtre = 'erreurs', montrees = 0;
  const E = () => M.examen, question = i => parId.get(E().ids[i]);
  const faite = i => E().rep[i] >= 0, direct = () => E().mode === 'direct';
  const duree = s => { const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60; return h ? `${h} h ${String(m).padStart(2, '0')}` : m ? `${m} min` : '⟦moins d’une minute|under a minute⟧'; };

  const montrer = vue => {
    VUES.forEach(v => { $(v).hidden = v !== vue; });
    document.body.classList.toggle('en-examen', vue === 'examen');
    document.body.classList.remove('feuille-ouverte');
    const base = $('langue').getAttribute('href').split('#')[0];
    $('langue').setAttribute('href', base + (vue === 'depart' ? '' : '#reprise'));
    clearInterval(horloge);
    if (vue === 'examen') horloge = setInterval(() => { if (!document.hidden) { E().sec++; chrono(); if (E().sec % 10 === 0) garder(); } }, 1000);
    document.title = D.titre;
    scrollTo({ top: 0, behavior: 'instant' });
  };

  // --- Départ ---
  const reglages = $('reglages'), choisies = () => [...reglages.querySelectorAll('[name=b]:checked')].map(c => c.value);
  const annoncer = () => {
    const n = +reglages.n.value, k = choisies().length, parts = k ? Moteur.repartir(n, Array(k).fill(1), () => 0) : [], min = Math.min(...parts), max = Math.max(...parts);
    reglages.querySelector('.commencer').disabled = !k;
    $('tirage').textContent = !k ? '⟦Choisissez au moins une matière.|Choose at least one subject.⟧' : k === 1 ? `⟦${n} questions dans une seule matière.|${n} questions in a single subject.⟧`
      : min === max ? `⟦${n} questions, soit ${min} par matière.|${n} questions, ${min} per subject.⟧` : `⟦${n} questions, soit ${min} ou ${max} par matière.|${n} questions, ${min} or ${max} per subject.⟧`;
  };
  const depart = () => {
    const x = E(), enCours = x && !x.fini;
    $('reprise').hidden = !enCours;
    if (enCours) $('reprise-etat').textContent = `⟦Question ${x.i + 1} sur ${x.ids.length}, ${pluriel(x.rep.filter(r => r >= 0).length, 'réponse donnée', 'réponses données')}|Question ${x.i + 1} of ${x.ids.length}, ${pluriel(x.rep.filter(r => r >= 0).length, 'answer given', 'answers given')}⟧`;
    $('historique').hidden = !M.essais.length;
    $('essais').replaceChildren(...M.essais.slice(0, 10).map(s => {
      const noms = s.b.length === BANQUES.length ? '⟦Toutes|All⟧' : s.b.map(b => D.matieres[b].nom).join(', ');
      return element('tr', '', `<td>${new Date(s.d).toLocaleDateString('⟦fr-CA|en-CA⟧', { day: 'numeric', month: 'long', year: 'numeric' })}</td><td data-l="⟦Matières|Subjects⟧">${noms}</td><td class="num" data-l="Questions">${s.n}</td><td class="num" data-l="⟦Durée|Time⟧">${duree(s.s)}</td><td class="num ${s.p >= 60 ? 'ok' : 'ko'}" data-l="⟦Note|Score⟧">${s.p}⟦ %|%⟧</td>`);
    }));
    annoncer();
    montrer('depart');
  };
  const seulement = b => { reglages.querySelectorAll('[name=b]').forEach(c => { c.checked = c.value === b; }); annoncer(); };

  const lancer = (questions, mode, banques) => {
    M.examen = { ids: questions.map(q => q.id), ordre: questions.map(q => Moteur.ordre(q)), rep: questions.map(() => -1), marq: questions.map(() => 0), i: 0, sec: 0, mode, banques, d: new Date().toISOString(), fini: false };
    garder();
    feuille();
    montrer('examen');
    afficher(0);
  };

  // --- Examen ---
  const chrono = () => { const s = E().sec; $('chrono').querySelector('time').textContent = [Math.floor(s / 3600), Math.floor(s / 60) % 60, s % 60].map((x, i) => (i ? String(x).padStart(2, '0') : x)).join(':'); };
  const feuille = () => $('bulles').replaceChildren(...E().ids.map((_, i) => { const li = element('li'), b = element('button', '', i + 1); b.type = 'button'; b.onclick = () => { document.body.classList.remove('feuille-ouverte'); afficher(i); }; li.append(b); return li; }));
  const etat = i => {
    const b = $('bulles').children[i].firstChild, juste = E().rep[i] === question(i).r, mots = [];
    b.className = [faite(i) && (direct() ? (juste ? 'oui' : 'pas-bon') : 'faite'), E().marq[i] && 'marquee'].filter(Boolean).join(' ');
    mots.push(faite(i) ? (direct() ? (juste ? '⟦bonne réponse|right answer⟧' : '⟦mauvaise réponse|wrong answer⟧') : '⟦répondue|answered⟧') : '⟦sans réponse|unanswered⟧');
    if (E().marq[i]) mots.push('⟦marquée|flagged⟧');
    b.setAttribute('aria-label', `Question ${i + 1}, ${mots.join(', ')}`);
    i === E().i ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current');
  };
  const compte = () => {
    const n = E().ids.length, faites = E().rep.filter(r => r >= 0).length;
    document.querySelector('.filet i').style.transform = `scaleX(${faites / n})`;
    $('legende').textContent = `⟦${pluriel(faites, 'réponse', 'réponses')} sur ${n}. Un cercle orange entoure les questions marquées.|${pluriel(faites, 'answer', 'answers')} out of ${n}. Flagged questions have an orange ring.⟧`;
  };
  const liens = q => `<p class="src">Source⟦ : |: ⟧${q.s.map(([nom, url, fr]) => (url ? `<a href="${url}"${url.startsWith('http') ? ' target="_blank" rel="noopener"' : ''}${fr ? ' hreflang="fr"' : ''}>${nom}</a>${fr ? ' <span class="fr-seul">(in French)</span>' : ''}` : nom)).join('; ')}</p>`;
  const signaler = q => `<a class="signaler" target="_blank" rel="noopener" href="https://github.com/ConstructoAI/guide-entrepreneur-construction-quebec/issues/new?title=${encodeURIComponent('Question ' + q.id)}">⟦Signaler une erreur|Report an error⟧</a>`;

  const corriger = i => {
    const q = question(i), donne = E().rep[i], juste = donne === q.r;
    $('choix').classList.add('corrige');
    $('choix').querySelectorAll('.choix').forEach(l => {
      const c = l.querySelector('input'), v = +c.value;
      c.disabled = true;
      if (v === q.r) { l.classList.add('bon'); l.append(element('span', 'sort', juste ? '⟦Bonne réponse|Right answer⟧' : '⟦La bonne réponse était celle-ci|This was the right answer⟧')); }
      else if (v === donne) { l.classList.add('non'); l.append(element('span', 'sort', '⟦Votre réponse|Your answer⟧')); }
    });
    $('retour').innerHTML = `<div class="encadre"><p class="t">${juste ? '⟦Bonne réponse|Right answer⟧' : '⟦Pas tout à fait|Not quite⟧'}</p><p>${q.e}</p>${liens(q)}<p class="src">${q.id}. ${signaler(q)}</p></div>`;
  };

  const afficher = (i, focus = true) => {
    const avant = E().i, q = question(i), n = E().ids.length, liste = $('choix');
    E().i = i;
    $('rang').innerHTML = `⟦Question ${i + 1} sur ${n}|Question ${i + 1} of ${n}⟧`;
    $('matiere').innerHTML = `${D.matieres[q.b].nom}, ${D.themes[q.m].nom}`;
    $('enonce').innerHTML = q.q;
    $('retour').innerHTML = '';
    liste.classList.remove('corrige');
    liste.replaceChildren(...E().ordre[i].map((v, k) => element('label', 'choix', `<input type="radio" name="r" value="${v}"${E().rep[i] === v ? ' checked' : ''}><span class="bulle" aria-hidden="true">${LETTRES[k]}</span><span>${q.c[v]}</span>`)));
    if (direct() && faite(i)) corriger(i);
    $('avant').disabled = i === 0;
    $('apres').textContent = i === n - 1 ? '⟦Terminer|Finish⟧' : '⟦Suivante|Next⟧';
    $('marquer').setAttribute('aria-pressed', String(!!E().marq[i]));
    $('marquer').textContent = E().marq[i] ? '⟦Marquée|Flagged⟧' : '⟦Marquer|Flag⟧';
    if (avant !== i && $('bulles').children[avant]) etat(avant);
    if ($('bulles').dataset.examen !== E().d) { E().ids.forEach((_, k) => etat(k)); $('bulles').dataset.examen = E().d; } else etat(i);
    compte();
    chrono();
    garder();
    document.title = `⟦Question ${i + 1} sur ${n}|Question ${i + 1} of ${n}⟧ | ${D.titre}`;
    if (focus) { $('enonce').focus({ preventScroll: true }); if (document.querySelector('.epreuve').getBoundingClientRect().top < 0) scrollTo({ top: $('examen').offsetTop, behavior: 'instant' }); }
  };
  const repondre = v => {
    const i = E().i;
    if (direct() && faite(i)) return;
    E().rep[i] = v;
    $('choix').querySelectorAll('input').forEach(c => { c.checked = +c.value === v; });
    if (direct()) corriger(i);
    etat(i);
    compte();
    garder();
  };
  const marquer = () => { const i = E().i; E().marq[i] = E().marq[i] ? 0 : 1; afficher(i, false); };
  const demanderFin = () => {
    const reste = E().rep.filter(r => r < 0).length;
    $('confirmer-p').textContent = !reste ? '⟦Vous avez répondu à toutes les questions.|You have answered every question.⟧'
      : direct() ? `⟦Il reste ${pluriel(reste, 'question', 'questions')} sans réponse. La note portera sur les questions répondues.|${pluriel(reste, 'question is', 'questions are')} still unanswered. The score will cover the questions you answered.⟧`
        : `⟦Il reste ${pluriel(reste, 'question', 'questions')} sans réponse. Chacune comptera comme une erreur.|${pluriel(reste, 'question is', 'questions are')} still unanswered. Each one will count as an error.⟧`;
    $('oui').disabled = reste === E().ids.length;
    $('confirmer').showModal();
  };
  const terminer = () => {
    const x = E(), notees = x.ids.map((_, i) => i).filter(i => !direct() || faite(i));
    x.fini = true;
    x.notees = notees;
    x.ids.forEach((id, i) => { if (faite(i)) M.vus[id] = (M.vus[id] || 0) + 1; });
    const r = Moteur.noter(notees.map(question), notees.map(i => x.rep[i]));
    M.essais.unshift({ d: x.d, b: x.banques, n: r.total, p: r.pourcent, s: x.sec });
    M.essais.length = Math.min(M.essais.length, 20);
    garder();
    bilan();
  };

  // --- Bilan ---
  const regle = (p, passe) => {
    const x = v => 20 + 5.6 * v, traits = Array.from({ length: 21 }, (_, k) => `<path d="M${x(k * 5)} 96v${k % 2 ? 10 : 18}"/>`).join('');
    const chiffres = [0, 20, 40, 60, 80, 100].map(v => `<text x="${x(v)}" y="136" text-anchor="middle">${v}</text>`).join('');
    return `<svg viewBox="0 0 600 150"><g stroke="#6cb8f6" stroke-width="2" fill="none"><path d="M20 96H580"/>${traits}</g><g fill="#a9cdee" font-family="JetBrains Mono,monospace" font-size="17">${chiffres}</g>
      <rect x="20" y="62" width="${Math.max(3, 5.6 * p)}" height="26" fill="${passe ? '#38bdf8' : '#ffb37a'}"/><path d="M${x(60)} 40V96" stroke="#f97316" stroke-width="4"/>
      <text x="${x(60)}" y="28" text-anchor="middle" fill="#fff" font-family="Barlow,sans-serif" font-size="19" font-weight="600">⟦Note de passage de la RBQ|RBQ pass mark⟧</text></svg>`;
  };
  const listes = () => { const x = E(), t = x.notees; return { erreurs: t.filter(i => x.rep[i] !== question(i).r), marquees: t.filter(i => x.marq[i]), toutes: t }; };
  const reviser = plus => {
    const x = E(), L = listes()[filtre], debut = plus ? montrees : 0;
    montrees = Math.min(L.length, debut + 25);
    const items = L.slice(debut, montrees).map(i => {
      const q = question(i), v = x.rep[i], juste = v === q.r;
      return element('li', '', `<p class="entete"><b>Question ${i + 1}</b> ${D.matieres[q.b].nom}, ${D.themes[q.m].nom} <code>${q.id}</code></p><p class="enonce">${q.q}</p>`
        + (juste ? '' : `<p class="rep pas-bon"><b>⟦Votre réponse|Your answer⟧</b><span>${v < 0 ? '⟦Aucune|None⟧' : q.c[v]}</span></p>`)
        + `<p class="rep oui"><b>${juste ? '⟦Bonne réponse, la vôtre|Right answer, yours⟧' : '⟦Bonne réponse|Right answer⟧'}</b><span>${q.c[q.r]}</span></p><p class="exp">${q.e}</p>${liens(q).replace('</p>', `. ${signaler(q)}</p>`)}`);
    });
    if (!L.length) items.push(element('li', '', filtre === 'erreurs' ? '⟦Aucune erreur. Bravo!|No mistakes. Well done!⟧' : '⟦Aucune question marquée.|No flagged questions.⟧'));
    plus ? $('revision').append(...items) : $('revision').replaceChildren(...items);
    $('suite').hidden = montrees >= L.length;
    $('filtre').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === filtre)));
  };
  const bilan = () => {
    const x = E(), Q = x.notees.map(question), r = Moteur.noter(Q, x.notees.map(i => x.rep[i])), L = listes();
    $('note').innerHTML = `${r.pourcent}⟦&nbsp;%|%⟧`;
    const ecart = r.bonnes - Moteur.PASSAGE * r.total;
    $('verdict').innerHTML = (Math.abs(ecart) < 1e-9 ? '⟦Vous atteignez tout juste la note de passage de la RBQ, qui est de 60&nbsp;%.|You are exactly at the RBQ pass mark of 60%.⟧'
      : ecart > 0 ? '⟦Vous dépassez la note de passage de la RBQ, qui est de 60&nbsp;%.|You are above the RBQ pass mark of 60%.⟧' : '⟦Vous êtes sous la note de passage de la RBQ, qui est de 60&nbsp;%.|You are below the RBQ pass mark of 60%.⟧')
      + ` ⟦${pluriel(r.bonnes, 'bonne réponse', 'bonnes réponses')} sur ${r.total}, en ${duree(x.sec)}.|${pluriel(r.bonnes, 'right answer', 'right answers')} out of ${r.total}, in ${duree(x.sec)}.⟧`;
    $('regle').innerHTML = regle(r.pourcent, r.reussi);
    $('sujets').replaceChildren(...BANQUES.filter(b => r.banques[b]).map(b => [b, r.banques[b]]).map(([b, t]) => element('div', 'sujet', `<h3>${D.matieres[b].nom} <span>${t.bonnes} ⟦sur|out of⟧ ${t.total}</span></h3>`
      + Object.keys(D.themes).filter(m => D.themes[m].b === b && r.matieres[m]).map(m => {
        const s = r.matieres[m], p = 100 * s.bonnes / s.total;
        return `<div class="ligne"><b>${D.themes[m].nom}</b><div class="rail"><i style="width:${p}%"${p < 60 ? ' class="sous"' : ''}></i></div><em>${s.bonnes}/${s.total}</em>${p < 60 ? `<a href="../index.html#${D.themes[m].guide}">⟦Relire la section|Reread section⟧ ${+D.themes[m].guide.slice(2)}</a>` : '<span></span>'}</div>`;
      }).join(''))));
    filtre = L.erreurs.length ? 'erreurs' : 'toutes';
    $('filtre').replaceChildren(...[['erreurs', '⟦À revoir|To review⟧'], ['marquees', '⟦Marquées|Flagged⟧'], ['toutes', '⟦Toutes|All⟧']].map(([f, nom]) => { const b = element('button', 'bouton', `${nom} (${L[f].length})`); b.type = 'button'; b.dataset.f = f; b.onclick = () => { filtre = f; reviser(); }; return b; }));
    $('refaire').hidden = !L.erreurs.length;
    reviser();
    montrer('bilan');
    $('note').focus({ preventScroll: true });
  };

  // --- Commandes ---
  reglages.addEventListener('change', annoncer);
  reglages.addEventListener('submit', e => { e.preventDefault(); const b = choisies(); if (b.length) lancer(Moteur.tirer(D.questions, b, +reglages.n.value, M.vus), reglages.mode.value, b); });
  document.querySelectorAll('[data-seul]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); seulement(a.dataset.seul); document.querySelector('.copie').scrollIntoView({ block: 'center' }); reglages.querySelector('.commencer').focus({ preventScroll: true }); }));
  $('reprendre').onclick = () => { feuille(); delete $('bulles').dataset.examen; montrer('examen'); afficher(E().i); };
  $('abandonner').onclick = () => { M.examen = null; garder(); depart(); };
  $('effacer').onclick = () => { M.essais = []; M.vus = {}; if (E()?.fini) M.examen = null; garder(); depart(); };
  $('choix').addEventListener('change', e => repondre(+e.target.value));
  $('avant').onclick = () => { if (E().i) afficher(E().i - 1); };
  $('apres').onclick = () => { E().i < E().ids.length - 1 ? afficher(E().i + 1) : demanderFin(); };
  $('marquer').onclick = marquer;
  $('finir').onclick = demanderFin;
  $('non').onclick = () => $('confirmer').close();
  $('oui').onclick = () => { $('confirmer').close(); terminer(); };
  $('ouvrir-feuille').onclick = () => { document.body.classList.add('feuille-ouverte'); $('fermer-feuille').focus(); };
  $('fermer-feuille').onclick = () => { document.body.classList.remove('feuille-ouverte'); $('ouvrir-feuille').focus(); };
  $('refaire').onclick = () => { const x = E(); lancer(Moteur.melanger(listes().erreurs.map(question)), 'direct', x.banques); };
  $('nouveau').onclick = depart;
  $('imprimer').onclick = () => { while (!$('suite').hidden) reviser(true); print(); };
  $('suite').onclick = () => reviser(true);
  document.addEventListener('keydown', e => {
    if ($('examen').hidden || $('confirmer').open || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'Escape') return document.body.classList.remove('feuille-ouverte');
    const k = LETTRES.indexOf(e.key.toUpperCase()), rang = k >= 0 ? k : '1234'.indexOf(e.key);
    if (rang >= 0 && e.key.length === 1) repondre(E().ordre[E().i][rang]);
    else if (e.key.toLowerCase() === 'm') marquer();
    else if (e.key === 'ArrowRight' && !e.target.matches('input')) $('apres').click();
    else if (e.key === 'ArrowLeft' && !e.target.matches('input')) $('avant').click();
  });
  addEventListener('pagehide', () => { if (E()) garder(); });

  const seul = new URLSearchParams(location.search).get('m');
  if (BANQUES.includes(seul)) seulement(seul);
  if (location.hash === '#reprise' && E()) { feuille(); E().fini ? bilan() : (montrer('examen'), afficher(E().i)); } else depart();
})();
