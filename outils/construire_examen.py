#!/usr/bin/env python3
"""Assemble le pré-examen dans ses deux langues. Chaque page est un seul fichier autonome.

  contenu/examen/*.md + gabarit/examen/  ->  pre-examen/index.html         (français)
                                             en/practice-exam/index.html   (anglais)

Usage :  python outils/construire_examen.py              refuse toute erreur dans les questions
         python outils/construire_examen.py --brouillon  assemble ce qui est déjà écrit
"""
import html
import json
import re
import sys

import construire as guide
import examen as banque

RACINE, GABARIT = guide.RACINE, guide.GABARIT / "examen"
PAGES = [("pre-examen/index.html", guide.SITE + "pre-examen/"), ("en/practice-exam/index.html", guide.SITE + "en/practice-exam/")]
DUREES = {"minute": 1, "minutes": 1, "min": 1, "h": 60, "heure": 60, "heures": 60, "jour": 1440, "jours": 1440, "semaine": 10080, "semaines": 10080,
          "mois": 43800, "an": 525600, "ans": 525600, "année": 525600, "années": 525600}
LONGUEURS = {"mm": 1, "cm": 10, "m": 1000}


def rangs_fixes(choix):
    """L'ordre croissant des choix chiffrés de même genre (30 jours, 6 mois, 1 an), sinon None : la page les mélangera."""
    valeurs, genres = [], set()
    for c in choix:
        v = banque.valeur(c, "fr")
        if v is None:
            return None
        m = re.search(r"\d\s*([^\W\d]+|[%$°])", re.sub(r"(?<=\d) (?=\d{3})", "", c))
        u = m[1] if m else ""
        genre, facteur = ("durée", DUREES[u]) if u in DUREES else ("longueur", LONGUEURS[u]) if u in LONGUEURS else (u, 1)
        genres.add(genre)
        valeurs.append(v * facteur)
    if len(genres) > 1 or len(set(valeurs)) < 4:
        return None
    return sorted(range(4), key=lambda i: valeurs[i])


def propre(texte, g):
    return guide.typo(html.escape(texte, quote=False), g)


def adresse(url, g):
    return guide.adresse_anglaise(url) if g and "//github.com/" not in url else (url, False)


def source(texte, S, fiches, g):
    """Les sources d'une question : [libellé, adresse, vrai si la page n'existe qu'en français]."""
    R = []
    for genre, code, arts in banque.sources_de(texte):
        if genre == "loi":
            loi, _, reglement = code.partition(" r.")
            url = "https://www.legisquebec.gouv.qc.ca/fr/document/" + (f"rc/{loi},%20r.%20{reglement}" if reglement else f"lc/{loi}") + "#se:" + arts[0].replace(".", "_").lower()
            nom = f"{S['lois'][code][g]}, " + (("art. ", "s. ") if len(arts) == 1 else ("art. ", "ss. "))[g] + ", ".join(arts)
        elif genre == "cnb":
            nom, url = f"{S['cnb'][g]} " + ", ".join(arts), S["cnb"][2]
        elif genre == "fiche":
            nom, url = f"{S['fiches'][g]} {code}" + ("" if g else f", {fiches[code]}"), S["fiches"][2]  # les titres de GCR sont en français
        elif genre == "page":
            nom, url = S["pages"][code][g], S["pages"][code][2]
        elif genre == "guide":
            R.append([propre(("Guide, section ", "Guide, section ")[g] + str(int(code[2:])), g), f"../index.html#{code}", 0])
            continue
        else:
            R.append([S["notion"][g], "", 0])
            continue
        url, fr = adresse(url, g)
        R.append([propre(nom, g), url, int(fr)])
    return R


def donnees(questions, M, S, fiches, g):
    langue, Q = ("fr", "en")[g], []
    for q in questions:
        t, fixe = q[langue], rangs_fixes(q["fr"]["bon"] + q["fr"]["faux"])
        choix, ordre = t["bon"] + t["faux"], fixe or [0, 1, 2, 3]
        Q.append({"id": q["id"], "b": q["matiere"][:3], "m": q["matiere"], "q": propre(t["q"], g), "c": [propre(choix[i], g) for i in ordre],
                  "r": ordre.index(0), "f": int(bool(fixe)), "e": propre(t["exp"], g), "s": source(q["source"], S, fiches, g)})
    return {"titre": ("Pré-examen RBQ et GCR", "RBQ and GCR practice exam")[g],
            "matieres": {b: {"nom": propre(m[langue], g)} for b, m in M.items()},
            "themes": {b + t: {"b": b, "nom": propre(v[langue], g), "guide": v["guide"]} for b, m in M.items() for t, v in m["themes"].items()},
            "questions": Q}


def assembler(g, questions, M, S, fiches):
    sortie, url_page = PAGES[g]
    css = guide.choisir((guide.GABARIT / "style.css").read_text(encoding="utf-8"), g) + "\n" + guide.choisir((GABARIT / "examen.css").read_text(encoding="utf-8"), g)
    css = re.sub(r"url\(polices/([^)]+)\)", lambda m: f"url(data:font/woff2;base64,{guide.b64(guide.GABARIT / 'polices' / m[1])})", css)
    css = css.replace(("Guide de l’entrepreneur en construction au Québec", "Québec construction contractor’s guide")[g], ("Pré-examen RBQ et GCR", "RBQ and GCR practice exam")[g])
    rangees = "".join(f'<label><input type="checkbox" name="b" value="{b}" checked><span>{m[("fr", "en")[g]]}</span><small>{sum(v["n"] for v in m["themes"].values())}</small></label>' for b, m in M.items())

    def lien(m):
        url, fr = adresse(html.unescape(m[1]), g)
        return f'<a href="{html.escape(url)}" target="_blank" rel="noopener"' + (' hreflang="fr" title="In French"' if fr else "") + f">{m[2]}</a>" + ('<span class="fr-seul"> (in French)</span>' if fr else "")
    page = guide.choisir((GABARIT / "page.html").read_text(encoding="utf-8"), g).replace("%%BANQUES%%", rangees)
    page = guide.typo(re.sub(r'<a href="(https?://[^"]+)">(.*?)</a>', lien, page, flags=re.S), g)
    D = donnees(questions, M, S, fiches, g)
    for cle, val in {
        "%%DATE%%": guide.VERIFIE_LE[g], "%%ADRESSE%%": url_page, "%%SITE%%": guide.SITE, "%%CSS%%": css,
        "%%LOGO%%": "data:image/png;base64," + guide.b64(guide.GABARIT / "logo-constructo-ai.png"),
        "%%JS%%": guide.choisir((GABARIT / "moteur.js").read_text(encoding="utf-8") + (GABARIT / "examen.js").read_text(encoding="utf-8"), g),
        "%%DONNEES%%": json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
    }.items():
        page = page.replace(cle, val)
    reste = re.findall(r"%%\w+%%|⟦[^⟧]{0,40}", page)
    f = RACINE / sortie
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(page, encoding="utf-8", newline="\n")
    print(f"{sortie} : {len(page.encode()) / 1024:.0f} Ko, {len(D['questions'])} questions, {sum(q['f'] for q in D['questions'])} à choix chiffrés")
    return [f"{sortie} : repères non remplacés {reste}"] if reste else []


def main():
    brouillon = "--brouillon" in sys.argv
    M, S = banque.lire_matieres(), banque.lire_sources()
    fiches = json.loads((banque.DOSSIER / "fiches-gcr.json").read_text(encoding="utf-8"))
    questions, problemes = [], []
    for b, m in M.items():
        for t, v in m["themes"].items():
            f = banque.DOSSIER / f"{b}{t}.md"
            Q, E = banque.lire(f) if f.exists() else ([], [f"{f.name} : fichier absent"])
            for q in Q:
                erreurs = banque.controler(q, S, None)[0]
                E += [f"{q['id']} {e}" for e in erreurs]
                if not brouillon or not erreurs:
                    questions.append(q)
            if len(Q) != v["n"]:
                E.append(f"{f.name} : {len(Q)} questions, {v['n']} attendues")
            problemes += E
    if problemes and not brouillon:
        sys.exit("\n".join(problemes[:40]) + f"\n{len(problemes)} problèmes : pages non assemblées (python outils/examen.py pour le détail)")
    problemes = assembler(0, questions, M, S, fiches) + assembler(1, questions, M, S, fiches)
    if guide.SANS_ANGLAIS:
        problemes.append(f"adresses sans page anglaise connue (python outils/liens_anglais.py) : {sorted(guide.SANS_ANGLAIS)}")
    if problemes:
        print("\n".join(problemes))
        if not brouillon:
            sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
