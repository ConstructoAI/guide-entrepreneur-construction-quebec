// Fabrique la version PDF du guide dans les deux langues, avec Chrome. À lancer après construire.py.
// Usage : node outils/pdf.mjs      (CHROME=chemin/vers/chrome si le navigateur n'est pas trouvé)
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const racine = join(dirname(fileURLToPath(import.meta.url)), '..');
const navigateur = [process.env.CHROME, 'C:/Program Files/Google/Chrome/Application/chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium'].find(c => c && existsSync(c));
if (!navigateur) throw new Error('Chrome introuvable : indiquez son chemin dans la variable CHROME');
const attendre = ms => new Promise(r => setTimeout(r, ms));

/* Page où commence chaque partie, lue dans le PDF : Chrome y note « /ch01 [114 0 R /XYZ …] », et /Kids donne l'ordre des pages. */
function pagesDesParties(octets) {
  const t = octets.toString('latin1');
  const objet = n => { const i = t.indexOf(`\n${n} 0 obj\n`); return t.slice(i, t.indexOf('\nendobj', i)); };
  const feuilles = n => { const o = objet(n); return o.includes('/Type /Pages') ? o.match(/\/Kids \[([^\]]*)\]/)[1].match(/\d+(?= 0 R)/g).flatMap(feuilles) : [n]; };
  const catalogue = t.slice(t.lastIndexOf('/Type /Catalog'));
  const ordre = feuilles(catalogue.match(/\/Pages (\d+) 0 R/)[1]);
  return Object.fromEntries([...objet(catalogue.match(/\/Dests (\d+) 0 R/)[1]).matchAll(/\/([\w-]+) \[(\d+) 0 R/g)].map(([, partie, page]) => [partie, ordre.indexOf(page) + 1]));
}

/* Un navigateur par langue : dans un seul, Chrome ralentit l'onglet qui n'est pas devant. */
async function imprimer(page, sortie, port) {
  const profil = mkdtempSync(join(tmpdir(), 'guide-pdf-'));
  const chrome = spawn(navigateur, ['--headless=new', '--disable-gpu', '--no-first-run', `--remote-debugging-port=${port}`, `--user-data-dir=${profil}`, 'about:blank'], { stdio: 'ignore' });
  const fini = new Promise(r => chrome.once('exit', r));
  try {
    let onglet;
    for (let i = 0; i < 80 && !onglet; i++) { try { onglet = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch { await attendre(150); } }
    if (!onglet) throw new Error('Chrome ne répond pas');
    const ws = new WebSocket(onglet.webSocketDebuggerUrl);
    await new Promise(r => { ws.onopen = r; });
    let n = 0;
    const attente = new Map();
    ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { attente.get(m.id)(m); attente.delete(m.id); } };
    const cdp = (method, params = {}) => new Promise((r, j) => { const id = ++n; attente.set(id, m => m.error ? j(new Error(`${method} : ${m.error.message}`)) : r(m.result)); ws.send(JSON.stringify({ id, method, params })); });

    await cdp('Page.enable');
    await cdp('Page.navigate', { url: pathToFileURL(join(racine, page)).href });
    for (let i = 0; i < 100; i++) { await attendre(100); if ((await cdp('Runtime.evaluate', { expression: 'location.protocol === "file:" && document.readyState' })).result.value === 'complete') break; }
    // Les liens relatifs deviennent des adresses publiques : sinon, le PDF contiendrait le chemin de votre ordinateur.
    await cdp('Runtime.evaluate', { awaitPromise: true, expression: `(async () => {
      const site = document.querySelector('link[rel=canonical]').href;
      for (const a of document.querySelectorAll('a[href]')) { const h = a.getAttribute('href'); if (!/^(#|https?:|mailto:|tel:)/.test(h)) a.setAttribute('href', new URL(h, site).href); }
      document.querySelectorAll('details').forEach(d => { d.open = true; });
      await document.fonts.ready;
    })()` });
    // La table des matières a besoin des numéros de page : on imprime, on les lit, on les inscrit, puis on réimprime jusqu'à ce qu'ils ne bougent plus.
    let octets, pages = '', stable = false;
    for (let essai = 0; essai < 4 && !stable; essai++) {
      const { data } = await cdp('Page.printToPDF', { preferCSSPageSize: true, printBackground: true, generateDocumentOutline: true, generateTaggedPDF: true });
      octets = Buffer.from(data, 'base64');
      const lues = JSON.stringify(pagesDesParties(octets));
      stable = lues === pages;
      pages = lues;
      const { result } = await cdp('Runtime.evaluate', { expression: `(p => [...document.querySelectorAll('.sommaire a')].filter(a => !(a.dataset.page = p[a.hash.slice(1)] ?? '')).length)(${pages})` });
      if (result.value !== 0) throw new Error(`${sortie} : ${result.value} lignes de la table des matières sans numéro de page`);
    }
    if (!stable) throw new Error(`${sortie} : les numéros de page changent à chaque impression`);
    writeFileSync(join(racine, sortie), octets);
    console.log(`${sortie} : ${(octets.length / 1e6).toFixed(1)} Mo, table des matières de ${Object.keys(JSON.parse(pages)).length} repères`);
    ws.close();
  } finally {
    chrome.kill();
    await Promise.race([fini, attendre(3000)]);
    try { rmSync(profil, { recursive: true, force: true }); } catch { /* Chrome tient encore un fichier : le système videra le dossier temporaire */ }
  }
}

const port = 9200 + Math.floor(Math.random() * 80);
await Promise.all([
  imprimer('index.html', 'guide-entrepreneur-construction-quebec.pdf', port),
  imprimer('en/index.html', 'quebec-construction-contractors-guide.pdf', port + 1),
]);
process.exit(0);
