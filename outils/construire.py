#!/usr/bin/env python3
"""Assemble le guide dans ses deux langues. Chaque page est un seul fichier autonome.

  contenu/fr/*.md + gabarit/  ->  index.html      (français)
  contenu/en/*.md + gabarit/  ->  en/index.html   (anglais)

Usage :  python outils/construire.py              refuse toute erreur
         python outils/construire.py --brouillon  signale les erreurs sans s'arrêter
Besoin : pip install markdown

Blocs reconnus dans les fichiers Markdown, en plus du Markdown habituel :
  - [ ] texte                 case à cocher (la page retient les cases cochées)
  :::astuce Titre             encadré ; aussi : attention, expert, exemple, avis
  :::figure nom | Légende     insère gabarit/figures/nom.svg ou nom.html
  :::calcul nom               insère gabarit/calculs/nom.html
  :::detail Titre             bloc replié, ouvert d'un clic et toujours ouvert dans le PDF
  :::modele Titre | fichier   modèle à copier ; fichier Word dans modeles/<langue>/fichier.docx
  :::                         ferme le bloc

Dans gabarit/, ⟦texte français|English text⟧ donne le texte dans les deux langues.
À la section 16, la table des lois et la liste des sources viennent des liens du texte : elles suivent le guide toutes seules.
Les fichiers anglais gardent les adresses françaises : gabarit/liens-en.json donne la page anglaise.
"""
import base64
import hashlib
import html
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import markdown

RACINE = Path(__file__).resolve().parent.parent
CONTENU = RACINE / "contenu"
GABARIT = RACINE / "gabarit"
SITE = "https://constructoai.github.io/guide-entrepreneur-construction-quebec/"

VERIFIE_LE = ("23 décembre 2026", "December 23, 2026")
LANGUES = [  # code, fichier produit, chemin vers la racine, adresse publique
    ("fr", "index.html", "", SITE),
    ("en", "en/index.html", "../", SITE + "en/"),
]
PARTIES = [
    (("Démarrer", "Start"), ["01", "02", "03", "04", "05", "06", "07"]),
    (("Vendre", "Sell"), ["08", "09", "10"]),
    (("Réaliser", "Build"), ["11", "12", "13"]),
    (("Grandir", "Grow"), ["14"]),
    (("Consulter", "Look up"), ["15", "16"]),
]
ENCADRES = {
    "astuce": ("Conseil de chantier", "Site tip"),
    "attention": ("Attention", "Watch out"),
    "expert": ("Pour aller plus loin", "Going further"),
    "exemple": ("Exemple chiffré", "Worked example"),
    "avis": ("Faites-vous conseiller", "Get advice"),
}
NBSP = "\u00a0"
LIENS_EN = json.loads(f.read_text(encoding="utf-8")) if (f := GABARIT / "liens-en.json").exists() else {}
SANS_ANGLAIS = set()  # adresses françaises absentes de liens-en.json
LOIS = json.loads((GABARIT / "lois.json").read_text(encoding="utf-8"))  # titres officiels, français et anglais


def choisir(texte, g):
    return re.sub(r"⟦(.*?)\|(.*?)⟧", lambda m: m.group(g + 1), texte, flags=re.S)


def slug(texte):
    t = unicodedata.normalize("NFKD", html.unescape(re.sub(r"<[^>]+>", "", texte)))
    t = re.sub(r"['\u2019]", " ", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60].strip("-")


MOIS_FR = "(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)"
MOIS_EN = "(?:January|February|March|April|May|June|July|August|September|October|November|December)"


def typo_fr(m):
    m = m.replace("'", "\u2019")
    m = re.sub(r"(?<![\d,])(\d{1,3}) (?=\d{3}(?!\d))", r"\1" + NBSP, m)
    m = re.sub(r"(?<=\d{3}) (?=\d{3}(?!\d))", NBSP, m)
    m = re.sub(r" ([$%:»])", NBSP + r"\1", m)
    m = m.replace("« ", "«" + NBSP)
    m = re.sub(r"(\d) (h|m|cm|mm|kg|km|m²|pi²|pi|po|kW)\b", r"\1" + NBSP + r"\2", m)
    m = re.sub(rf"\b(\d{{1,2}}|1er) (?={MOIS_FR}\b)", r"\1" + NBSP, m)
    m = re.sub(r"\b1er\b", "1<sup>er</sup>", m)
    m = re.sub(r"\b1re\b", "1<sup>re</sup>", m)
    return re.sub(r"\b(\d{1,2})e\b", r"\1<sup>e</sup>", m)


def typo_en(m):
    m = re.sub(r"(^|[\s(\[])\"", "\\1\u201c", m).replace('"', "\u201d").replace("'", "\u2019")
    m = re.sub(rf"\b({MOIS_EN}) (?=\d{{1,2}}\b)", r"\1" + NBSP, m)
    return re.sub(r"(\d) (h|m|cm|mm|kg|km|m²|ft²|ft|kW)\b", r"\1" + NBSP + r"\2", m)


def typo(source, g):
    """Typographie de la langue, dans le texte seulement (jamais dans les balises)."""
    sortie, protege = [], 0
    for morceau in re.split(r"(<[^>]+>)", source):
        if morceau.startswith("<"):
            if re.match(r"<(pre|code|script|style|textarea)\b", morceau):
                protege += 1
            elif re.match(r"</(pre|code|script|style|textarea)>", morceau):
                protege = max(0, protege - 1)
        elif not protege and morceau.strip():
            morceau = (typo_fr, typo_en)[g](morceau)
        sortie.append(morceau)
    return "".join(sortie)


def en_ligne(texte):
    h = markdown.markdown(texte.strip(), extensions=["sane_lists"])
    return re.sub(r"^<p>|</p>$", "", h.strip())


def adresse_anglaise(url):
    """Page anglaise d'une adresse française, et vrai si la page n'existe qu'en français."""
    if "legisquebec.gouv.qc.ca/fr/" in url:
        return url.replace("/fr/document/lc/", "/en/document/cs/").replace("/fr/document/rc/", "/en/document/cr/").replace("/fr/pdf/", "/en/pdf/"), False
    base = url.split("#")[0]
    if base not in LIENS_EN:
        SANS_ANGLAIS.add(base)
        return url, False
    return (LIENS_EN[base], False) if LIENS_EN[base] else (url, True)


class Chapitre:
    def __init__(self, fichier, g, racine, jumeau=None):
        self.fichier, self.g, self.racine, self.jumeau = fichier, g, racine, jumeau
        self.num = fichier.name[:2]
        self.id = "ch" + self.num
        brut = fichier.read_text(encoding="utf-8").strip()
        premiere, _, corps = brut.partition("\n")
        self.titre = re.sub(r"^##\s*(\d+\.)?\s*", "", premiere).strip()
        morceaux = corps.strip().split("\n\n", 1)
        self.blocs, self.sous, self.liens, self.cles, self.modeles, self.n_listes = [], [], [], [], [], 0
        amorce = self.liens_externes(en_ligne(morceaux[0]))
        self.html = typo(self.finir(self.rendre(morceaux[1] if len(morceaux) > 1 else "")), g)
        self.amorce = typo(amorce, g)
        self.minutes = max(1, round(len(re.sub(r"<[^>]+>", " ", self.html).split()) / 210))

    def erreur(self, message):
        sys.exit(f"{self.fichier.parent.name}/{self.fichier.name} : {message}")

    # --- blocs ---------------------------------------------------------------
    def garder(self, h):
        self.blocs.append(h)
        return f"\n\n§§{len(self.blocs) - 1}§§\n\n"

    def rendre(self, texte):
        texte = re.sub(r"^:::(\w+)[ \t]*([^\n]*)\n(.*?)^:::[ \t]*$", self.directive, texte, flags=re.S | re.M)
        texte = re.sub(r"(?:^\|[^\n]*\n?)+", self.tableau, texte, flags=re.M)
        texte = re.sub(r"(?:^- \[ \] [^\n]*\n?)+", self.cases, texte, flags=re.M)
        h = markdown.markdown(texte, extensions=["sane_lists", "attr_list"])
        return re.sub(r"<ul>(?=\s*<li>☐ )", '<ul class="a-cocher">', h)  # la case remplace la puce

    def directive(self, m):
        genre, arg, corps = m.group(1), m.group(2).strip(), m.group(3)
        titre, _, option = (x.strip() for x in arg.partition("|"))
        if genre in ENCADRES:
            h = self.rendre(corps)
            nom = ENCADRES[genre][self.g]
            marque = "" if not titre else f'<span class="genre">{nom}</span>'
            return self.garder(f'<aside class="encadre {genre}">{marque}<p class="t">{en_ligne(titre) if titre else nom}</p>{h}</aside>')
        if genre == "detail":
            return self.garder(f"<details><summary>{en_ligne(titre)}</summary>{self.rendre(corps)}</details>")
        if genre == "figure":
            f = next((GABARIT / "figures" / (titre + e) for e in (".svg", ".html") if (GABARIT / "figures" / (titre + e)).exists()), None)
            if not f:
                self.erreur(f"figure introuvable « {titre} »")
            return self.garder(f'<figure id="fig-{titre}">{choisir(f.read_text(encoding="utf-8"), self.g)}<figcaption>{en_ligne(option or corps)}</figcaption></figure>')
        if genre == "calcul":
            f = GABARIT / "calculs" / (titre + ".html")
            if not f.exists():
                self.erreur(f"calcul introuvable « {titre} »")
            return self.garder(choisir(f.read_text(encoding="utf-8"), self.g))
        if genre == "modele":
            i = len(self.modeles)  # l'anglais reprend l'ancre française : le même lien marche dans les deux langues
            ident = self.jumeau.modeles[i] if self.jumeau and i < len(self.jumeau.modeles) else "modele-" + slug(titre)
            self.modeles.append(ident)
            mot = ""
            if option:
                langue = LANGUES[self.g][0]
                if not (RACINE / "modeles" / langue / (option + ".docx")).exists() and "--brouillon" not in sys.argv:
                    self.erreur(f"fichier Word absent : modeles/{langue}/{option}.docx")
                mot = f'<a class="bouton" href="{self.racine}modeles/{langue}/{option}.docx" download>{("Télécharger en Word", "Download in Word")[self.g]}</a>'
            return self.garder(
                f'<article class="modele" id="{ident}"><header><h4>{en_ligne(titre)}</h4><div class="actions">'
                f'<button type="button" class="bouton copier" data-cible="{ident}-texte">{("Copier le texte", "Copy the text")[self.g]}</button>{mot}</div></header>'
                f'<div class="feuille" id="{ident}-texte">{self.rendre(corps)}</div></article>')
        self.erreur(f"bloc inconnu « {genre} »")

    def tableau(self, m):
        lignes = [l.strip().strip("|") for l in m.group(0).strip().split("\n")]
        rang = [[c.strip() for c in re.split(r"(?<!\\)\|", l)] for l in lignes]
        if len(rang) < 2 or not all(re.fullmatch(r":?-{2,}:?", c) for c in rang[1]):
            return m.group(0)
        tete, align, corps = rang[0], ["num" if c.endswith(":") else "" for c in rang[1]], rang[2:]
        for r in corps:
            if len(r) != len(tete):
                self.erreur(f"ligne de tableau à {len(r)} colonnes au lieu de {len(tete)} : {r[0][:50]}")
        cl = lambda i: f' class="{align[i]}"' if align[i] else ""
        etiq = [html.escape(re.sub(r"[*`]|\]\([^)]*\)|\[", "", c), quote=True) for c in tete]
        h = "".join(f"<th scope=\"col\"{cl(i)}>{en_ligne(c)}</th>" for i, c in enumerate(tete))
        t = ""
        for r in corps:  # une ligne toute en gras est une ligne de total
            total = ' class="total"' if len(r) > 1 and all(re.fullmatch(r"\*\*.*\*\*|", c) for c in r) else ""
            t += f"<tr{total}>" + "".join(f'<td data-l="{etiq[i]}"{cl(i)}>{en_ligne(c)}</td>' for i, c in enumerate(r)) + "</tr>"
        if not any(tete):  # en-tête vide : fiche à deux colonnes, nom à gauche et valeur à droite
            nom = ("Renseignements", "Details")[self.g]
            t = "".join(f'<tr><th scope="row">{en_ligne(r[0])}</th>' + "".join(f"<td>{en_ligne(c)}</td>" for c in r[1:]) + "</tr>" for r in corps)
            return self.garder(f'<div class="tableau fiche" tabindex="0" role="region" aria-label="{nom}"><table><tbody>{t}</tbody></table></div>')
        large = " large" if len(tete) > 4 else ""
        large += " signatures" if "Signature" in tete else ""
        return self.garder(f'<div class="tableau{large}" tabindex="0" role="region" aria-label="{etiq[0]}"><table><thead><tr>{h}</tr></thead><tbody>{t}</tbody></table></div>')

    def cases(self, m):
        """Les deux langues partagent la même clé : une case cochée en français l'est aussi en anglais."""
        self.n_listes += 1
        items = ""
        for l in m.group(0).strip().split("\n"):
            texte = l[6:].strip()
            i = len(self.cles)
            jumelle = self.jumeau.cles[i] if self.jumeau and i < len(self.jumeau.cles) else None
            cle = jumelle or hashlib.sha1((self.num + texte).encode()).hexdigest()[:8]
            self.cles.append(cle)
            items += f'<li><label><input type="checkbox" id="c{cle}"><span>{en_ligne(texte)}</span></label></li>'
        return self.garder(f'<ul class="cases" data-liste="{self.id}-{self.n_listes}">{items}</ul>')

    # --- finition ------------------------------------------------------------
    def finir(self, h):
        for _ in range(6):
            h, n = re.subn(r"(?:<p>)?\s*§§(\d+)§§\s*(?:</p>)?", lambda m: self.blocs[int(m.group(1))], h)
            if not n:
                break
        vus = {}
        vers = ("Lien vers cette partie", "Link to this section")[self.g]

        def titre3(m):
            s = slug(m.group(1))
            vus[s] = vus.get(s, 0) + 1
            ident = f"{self.id}-{s}" + (f"-{vus[s]}" if vus[s] > 1 else "")
            self.sous.append((ident, re.sub(r"<[^>]+>", "", m.group(1))))
            return f'<h3 id="{ident}">{m.group(1)}<a class="ancre" href="#{ident}" aria-label="{vers}">#</a></h3>'

        h = re.sub(r"<h3>(.*?)</h3>", titre3, h)
        return self.liens_externes(h)

    def liens_externes(self, h):
        h = re.sub(r'href="pre-examen(\?[^"]*)?"', lambda m: f'href="{("pre-examen", "practice-exam")[self.g]}/index.html{m.group(1) or ""}"', h)
        def lien(m):
            url, texte = html.unescape(m.group(1)), m.group(2)
            seulement_fr = False
            if self.g:
                url, seulement_fr = adresse_anglaise(url)
            self.liens.append((url, re.sub(r"<[^>]+>", "", texte), seulement_fr))
            suite = ' hreflang="fr" title="In French">' + texte + '</a><span class="fr-seul"> (in French)</span>' if seulement_fr else ">" + texte + "</a>"
            return f'<a href="{html.escape(url)}" target="_blank" rel="noopener"{suite}'
        return re.sub(r'<a href="(https?://[^"]+)">(.*?)</a>', lien, h, flags=re.S)


def b64(chemin):
    return base64.b64encode(chemin.read_bytes()).decode()


def cle_url(url):
    return url.split("#")[0].rstrip("/")


def sources(chapitres, g):
    """Liste complète des pages liées, chapitre par chapitre, sans doublon."""
    h = ""
    for c in chapitres:
        vus, items = set(), ""
        for url, texte, seulement_fr in c.liens:
            if cle_url(url) in vus:
                continue
            vus.add(cle_url(url))
            hote = re.sub(r"^www\.", "", url.split("/")[2]) + (" (in French)" if seulement_fr else "")
            items += f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener">{texte}</a> <span class="hote">{hote}</span></li>'
        if items:
            h += f"<details><summary>{c.titre} <span class=\"hote\">{len(vus)} {('lien', 'link')[g] + 's' * (len(vus) > 1)}</span></summary><ul>{items}</ul></details>"
    return h


def lois(chapitres, g):
    """Les lois et règlements du Québec cités dans le guide, avec les sections qui en parlent."""
    cites = {}
    for c in chapitres:
        for url, *_ in c.liens:
            if m := re.search(r"legisquebec\.gouv\.qc\.ca/\w+/(?:document|pdf)/\w+/([^#?]+)", url):
                ref = unquote(m.group(1)).replace(", R.", ", r.").removesuffix(".pdf")
                if not all(LOIS.get(ref, [])[:2]) or ref not in LOIS:
                    sys.exit(f"gabarit/lois.json : ajoutez le titre officiel de « {ref} », en français et en anglais")
                cites.setdefault(ref, (url.split("#")[0], set()))[1].add(c.num)
    ordre = lambda ref: [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.findall(r"\d+|[^\d\s,.()-]+", ref)]
    noms = (("Référence", "Loi ou code", "Sections"), ("Reference", "Act or code", "Sections")), (("Référence", "Règlement", "Sections"), ("Reference", "Regulation", "Sections"))
    h = ""
    for reglement in (False, True):
        refs = sorted((r for r in cites if (", r." in r) == reglement), key=ordre)
        tete = noms[reglement][g]
        rangs = "".join(
            f'<tr><td data-l="{tete[0]}">{ref}</td><td data-l="{tete[1]}"><a href="{html.escape(cites[ref][0])}" target="_blank" rel="noopener">{html.escape(LOIS[ref][g], quote=False)}</a></td>'
            f'<td data-l="{tete[2]}">' + ", ".join(f'<a href="#ch{n}">{int(n)}</a>' for n in sorted(cites[ref][1])) + "</td></tr>" for ref in refs)
        titre = (("Lois, codes et chartes", "Acts, codes and charters"), ("Règlements", "Regulations"))[reglement][g]
        h += (f'<details><summary>{titre} <span class="hote">{len(refs)} {("textes", "texts")[g]}</span></summary><div class="tableau lois" tabindex="0" role="region" aria-label="{titre}">'
              f'<table><thead><tr>' + "".join(f'<th scope="col">{x}</th>' for x in tete) + f"</tr></thead><tbody>{rangs}</tbody></table></div></details>")
    return h


def assembler(g, jumeaux):
    langue, sortie, racine, adresse = LANGUES[g]
    chapitres = [Chapitre(f, g, racine, jumeaux.get(f.name[:2])) for f in sorted((CONTENU / langue).glob("[0-9][0-9]-*.md"))]
    if not chapitres:
        return {}, f"{sortie} : aucun chapitre"
    par_num = {c.num: c for c in chapitres}
    total = max(int(c.num) for c in chapitres)
    t = lambda x: typo(x, g)

    nav, corps = "", ""
    if "00" in par_num:
        c = par_num["00"]
        corps += f'<section class="accueil" id="ch00"><h2>{t(c.titre)}</h2><p class="amorce">{c.amorce}</p><div class="corps">{c.html}</div></section>'
        nav += f'<li><a href="#ch00">{t(c.titre)}</a></li>'
    for partie, nums in PARTIES:
        presents = [par_num[n] for n in nums if n in par_num]
        if not presents:
            continue
        nav += f'<li class="partie">{partie[g]}</li>'
        for c in presents:
            sous = "".join(f'<li><a href="#{i}">{t(html.escape(html.unescape(x), quote=False))}</a></li>' for i, x in c.sous)
            nav += f'<li class="ch" data-ch="{c.id}"><a href="#{c.id}"><span class="n">{int(c.num)}</span>{t(c.titre)}</a><ul>{sous}</ul></li>'
            n_src = len({cle_url(u) for u, *_ in c.liens})
            bande = [(("Feuille", "Sheet")[g], f"{int(c.num)} {('de', 'of')[g]} {total}"), (("Lecture", "Reading time")[g], f"{c.minutes} min"), (("Vérifié le", "Checked on")[g], VERIFIE_LE[g])]
            if n_src:
                bande.insert(2, (("Sources liées", "Linked sources")[g], str(n_src)))
            corps += (
                f'<section class="chapitre" id="{c.id}"><header class="cartouche plan"><span class="numero" aria-hidden="true">{int(c.num)}</span>'
                f'<h2>{t(c.titre)}</h2><p class="amorce">{c.amorce}</p><dl>'
                + "".join(f"<div><dt>{a}</dt><dd>{t(b)}</dd></div>" for a, b in bande)
                + f'</dl></header><div class="corps">{c.html}</div></section>')

    css = choisir((GABARIT / "style.css").read_text(encoding="utf-8"), g)
    css = re.sub(r"url\(polices/([^)]+)\)", lambda m: f"url(data:font/woff2;base64,{b64(GABARIT / 'polices' / m.group(1))})", css)
    page = t(choisir((GABARIT / "page.html").read_text(encoding="utf-8"), g))
    for cle, val in {
        "%%HERO%%": t(choisir((GABARIT / "figures" / "maison.svg").read_text(encoding="utf-8"), g)),
        "%%NAV%%": nav,
        "%%CORPS%%": corps.replace("%%SOURCES%%", t(sources(chapitres, g))).replace("%%LOIS%%", t(lois(chapitres, g))),
        "%%DATE%%": VERIFIE_LE[g],
        "%%ADRESSE%%": adresse,
        "%%LOGO%%": "data:image/png;base64," + b64(GABARIT / "logo-constructo-ai.png"),
        "%%CSS%%": css,
        "%%JS%%": choisir((GABARIT / "script.js").read_text(encoding="utf-8"), g),
        "%%CALCULS%%": choisir((GABARIT / "calculs.js").read_text(encoding="utf-8"), g),
    }.items():
        page = page.replace(cle, val)

    reste = re.findall(r"%%\w+%%|§§\d+§§|⟦[^⟧]{0,40}", page)
    ancres = re.findall(r'\bid="([^"]+)"', page)
    doubles = sorted({a for a in ancres if ancres.count(a) > 1})
    casses = sorted({a for a in re.findall(r'href="#([^"]+)"', page) if a not in set(ancres)})
    probleme = ""
    if reste or casses or doubles:
        probleme = f"{sortie} : repères non remplacés {reste} ; liens internes brisés {casses} ; identifiants en double {doubles}"
    (RACINE / sortie).parent.mkdir(exist_ok=True)
    (RACINE / sortie).write_text(page, encoding="utf-8", newline="\n")
    mots = len(re.sub(r"<[^>]+>", " ", corps).split())
    print(f"{sortie} : {len(page.encode()) / 1024:.0f} Ko, {len(chapitres)} chapitres, environ {mots} mots, {sum(len(c.liens) for c in chapitres)} liens externes")
    return par_num, probleme


def main():
    francais, p1 = assembler(0, {})
    _, p2 = assembler(1, francais)
    problemes = [p for p in (p1, p2) if p]
    if SANS_ANGLAIS:
        problemes.append(f"{len(SANS_ANGLAIS)} adresses sans page anglaise connue (python outils/liens_anglais.py) : " + ", ".join(sorted(SANS_ANGLAIS)[:6]))
    if problemes:
        print("\n".join(problemes))
        if "--brouillon" not in sys.argv:
            sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
