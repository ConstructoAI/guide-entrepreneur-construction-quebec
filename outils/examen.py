#!/usr/bin/env python3
"""Banque de questions du pré-examen : lecture et contrôle.

Usage : python outils/examen.py                 toutes les banques
        python outils/examen.py adm1 gcr6       seulement ces matières
        python outils/examen.py --copies DOSSIER   vérifie aussi que les articles cités existent
                                                   (DOSSIER contient lois/, codes/ et fiches_gcr.json)

Les questions sont dans contenu/examen/<banque><matière>.md. Une question s'écrit ainsi,
la bonne réponse toujours en premier (la page mélange les choix) :

## adm1-001 | calcul | notion
= 1000*1.05 => 1050
FR Question?
+ Bonne réponse
- Mauvaise réponse
- Mauvaise réponse
- Mauvaise réponse
> Explication.
EN Question?
+ Right answer
- Wrong answer
- Wrong answer
- Wrong answer
> Explanation.

Code de sortie 1 s'il reste une erreur. Les avis (« à voir ») n'arrêtent rien.
"""
import ast
import json
import math
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "contenu" / "examen"
TYPES = ("regle", "cas", "calcul", "notion")
ENTETE = re.compile(r"^## ([a-z]{3}\d{1,2})-(\d{3}) \| (\w+) \| (.+)$")
VIDES = set("""le la les l un une des du de d et ou à a au aux en dans par pour sur avec sans est sont qui que qu quoi quel quelle quels quelles
ce cet cette ces il elle ils elles on se s son sa ses leur leurs ne pas plus moins doit doivent peut peuvent être avoir fait faire vous votre vos n y si
selon lorsque lorsqu quand combien entre comme chez tout toute tous toutes autre autres même entrepreneur""".split())
MOTS_NOMBRES = {"un": 1, "une": 1, "premier": 1, "première": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9,
                "dix": 10, "onze": 11, "douze": 12, "quinze": 15, "vingt": 20, "trente": 30, "soixante": 60, "quatre-vingt-dix": 90, "cent": 100}


def lire_matieres():
    return json.loads((DOSSIER / "matieres.json").read_text(encoding="utf-8"))


def lire_sources():
    return json.loads((DOSSIER / "sources.json").read_text(encoding="utf-8"))


def lire(fichier):
    """Les questions d'un fichier, et les erreurs de forme."""
    Q, erreurs, q, langue = [], [], None, None
    for n, ligne in enumerate(fichier.read_text(encoding="utf-8").splitlines(), 1):
        l = ligne.rstrip()
        if not l or l.startswith("<!--"):
            continue
        if l.startswith("## "):
            m = ENTETE.match(l)
            if not m:
                erreurs.append(f"{fichier.name}:{n} en-tête mal formé : {l[:80]}")
                q = None
                continue
            q = {"id": f"{m[1]}-{m[2]}", "matiere": m[1], "rang": int(m[2]), "type": m[3], "source": m[4].strip(), "calcul": None,
                 "fr": {"q": "", "bon": [], "faux": [], "exp": ""}, "en": {"q": "", "bon": [], "faux": [], "exp": ""}}
            Q.append(q)
            langue = None
        elif q is None:
            erreurs.append(f"{fichier.name}:{n} ligne hors d'une question : {l[:60]}")
        elif l.startswith("= "):
            q["calcul"] = l[2:].strip()
        elif l.startswith(("FR ", "EN ")):
            langue = l[:2].lower()
            q[langue]["q"] = l[3:].strip()
        elif langue is None:
            erreurs.append(f"{q['id']} : texte avant FR : {l[:60]}")
        elif l.startswith("+ "):
            q[langue]["bon"].append(l[2:].strip())
        elif l.startswith("- "):
            q[langue]["faux"].append(l[2:].strip())
        elif l.startswith("> "):
            q[langue]["exp"] += (" " if q[langue]["exp"] else "") + l[2:].strip()
        else:
            erreurs.append(f"{q['id']} : ligne non reconnue : {l[:60]}")
    return Q, erreurs


def nombres(texte, langue):
    """Les nombres d'un texte, ramenés à une même écriture dans les deux langues."""
    t = re.sub(r"\b(\d+)(?:er|re|e|st|nd|rd|th)\b", r"\1", texte)
    if langue == "fr":
        t = re.sub(r"(?<=\d)[    ](?=\d{3}(?!\d))", "", t)
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    else:
        t = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", t)
    return Counter(x.rstrip("0").rstrip(".") if "." in x else x for x in re.findall(r"\d+(?:\.\d+)?", t))


def valeur(texte, langue):
    """La valeur d'un choix qui ne contient qu'un nombre, sinon None."""
    n = list(nombres(texte, langue).elements())
    return float(n[0]) if len(n) == 1 else None


def evaluer(expression):
    """Calcule une expression simple : + - * / ** ( ) et round, ceil, floor, sqrt, min, max."""
    permis = {"round": round, "ceil": math.ceil, "floor": math.floor, "sqrt": math.sqrt, "min": min, "max": max, "pi": math.pi}
    arbre = ast.parse(expression, mode="eval")
    for noeud in ast.walk(arbre):
        if not isinstance(noeud, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Call, ast.Name, ast.Load, ast.operator, ast.unaryop)):
            raise ValueError(f"élément refusé : {type(noeud).__name__}")
        if isinstance(noeud, ast.Name) and noeud.id not in permis:
            raise ValueError(f"nom refusé : {noeud.id}")
    return eval(compile(arbre, "calcul", "eval"), {"__builtins__": {}}, permis)


def sources_de(texte):
    """« CCQ-1991 2118, 2120 ; guide ch10 » -> [("loi", "CCQ-1991", ["2118", "2120"]), ("guide", "ch10", [])]"""
    R = []
    for s in (x.strip() for x in texte.split(" ; ")):
        if s == "notion":
            R.append(("notion", "", []))
        elif m := re.fullmatch(r"guide (ch\d\d)", s):
            R.append(("guide", m[1], []))
        elif s.startswith("CNB "):
            R.append(("cnb", "CNB", [a.strip().rstrip(".") for a in s[4:].split(",")]))
        elif s.startswith("FT"):
            R.append(("fiche", s, []))
        elif m := re.fullmatch(r"([A-Z][A-Z0-9.\-]*(?: r\.[\d.]+)?) (\d[\d., A-Za-z\-]*)", s):
            R.append(("loi", m[1], [a.strip().rstrip(".") for a in m[2].split(",")]))
        else:
            R.append(("page", s, []))
    return R


class Copies:
    """Textes officiels gardés en local : sert à vérifier que les articles cités existent."""

    def __init__(self, dossier):
        self.d = Path(dossier)
        sys.path.insert(0, str(self.d.parent / "outils"))
        from loi import articles
        self._lire, self._lois = articles, {}
        self.cnb = defaultdict(str)
        for nom in ("cnb2020-fr.json", "decret-fr.json"):
            for e in json.loads((self.d / "codes" / nom).read_text(encoding="utf-8")):
                self.cnb[e["num"]] += " " + e.get("titre", "") + " " + " ".join(e["txt"])
                for m in re.finditer(r"(?:« ?|(?<= ))(\d+\.\d+\.\d+\.\d+)\. (?=[A-ZÀ-Ý][^.;»]{3,90} 1\) )", " ".join(e["txt"])):  # article ajouté par le Québec à la suite d'un autre
                    self.cnb[m[1]] += " " + " ".join(e["txt"])[m.start():]
        self.fiches = {}
        for f in json.loads((self.d / "fiches_gcr.json").read_text(encoding="utf-8")):
            if f["code"]:
                self.fiches[f["code"]] = (self.d / "gcr-fiches" / f["texte"]).read_text(encoding="utf-8", errors="replace")

    def texte(self, genre, code, article=None):
        if genre == "loi":
            if code not in self._lois:
                self._lois[code] = self._lire(code)
            return self._lois[code].get(article)
        if genre == "cnb":
            return self.cnb.get(article)
        return self.fiches.get(code)


def nombres_du_texte(texte):
    n = set(nombres(texte, "fr"))
    for mot, v in MOTS_NOMBRES.items():
        if re.search(rf"(?i)\b{mot}\b", texte):
            n.add(str(v))
    return n


def mots(texte):
    t = unicodedata.normalize("NFC", texte.lower()).replace("’", "'")
    return {m for m in re.findall(r"[a-zà-ÿ0-9]+", t) if m not in VIDES and (len(m) > 2 or m.isdigit())}


def controler(q, sources, copies):
    E, A = [], []
    if q["type"] not in TYPES:
        E.append(f"type inconnu : {q['type']}")
    for g in ("fr", "en"):
        b, nom = q[g], g.upper()
        choix = b["bon"] + b["faux"]
        if not b["q"]:
            E.append(f"{nom} : question absente")
            continue
        if len(b["bon"]) != 1 or len(b["faux"]) != 3:
            E.append(f"{nom} : il faut 1 bonne réponse et 3 mauvaises ({len(b['bon'])} et {len(b['faux'])})")
        if len({re.sub(r"\W+", " ", c.lower()).strip() for c in choix}) != len(choix):
            E.append(f"{nom} : deux choix identiques")
        if not b["q"].endswith(("?", ":")):
            E.append(f"{nom} : la question doit finir par « ? » ou « : »")
        if not b["exp"]:
            E.append(f"{nom} : explication absente")
        if len(b["q"]) > 480 or any(len(c) > 190 for c in choix) or len(b["exp"]) > 520:
            E.append(f"{nom} : trop long (question {len(b['q'])}, choix {max(map(len, choix), default=0)}, explication {len(b['exp'])})")
        tout = " | ".join([b["q"], *choix, b["exp"]])
        if re.search(r"(?i)toutes? ces réponses|aucune de ces réponses|all of the above|none of the above|réponses? [ABCD]\b|answers? [ABCD]\b|both a and b", tout):
            E.append(f"{nom} : choix du genre « toutes ces réponses » ou renvoi à une lettre")
        if re.search(r"[—–]|[\U0001F300-\U0001FAFF☀-➿]", tout):
            E.append(f"{nom} : tiret long ou emoji")
        if re.search(r"\s[;!?]", tout) or "  " in tout:
            E.append(f"{nom} : espace de trop")
        if g == "fr" and re.search(r"\d%|\$\d|\d\$|\d,\d{3}(?!\d)", tout):
            E.append("FR : écrire « 5 % », « 1 000 $ » et la virgule décimale")
        if g == "en" and re.search(r"\d %|\d \$|\d\$|(?<![\d.])\d{1,3} \d{3}(?!\d)(?! \d{3}-)", tout):
            E.append("EN : écrire « 5% », « $1,000 » et le point décimal")
        if g == "fr" and re.search(r"(?i:\b(lequel|laquelle|lesquels|lesquelles|quel|quelle)\b.{0,80}\b(n'est|ne sont|ne fait|ne doit|ne peut)\b.{0,20}\bpas\b)|\bPAS\b|(?i:\bsauf\b.{0,12}[?:]$)", b["q"]):
            A.append("question négative : au plus une sur 20")
    fr, en = q["fr"], q["en"]
    if fr["bon"] and en["bon"] and len(fr["faux"]) == len(en["faux"]) == 3:
        for nom, a, b in [("question", fr["q"], en["q"]), ("bonne réponse", fr["bon"][0], en["bon"][0]),
                          *[(f"mauvaise réponse {i + 1}", x, y) for i, (x, y) in enumerate(zip(fr["faux"], en["faux"]))], ("explication", fr["exp"], en["exp"])]:
            na, nb = nombres(a, "fr"), nombres(b, "en")
            if na != nb:
                E.append(f"nombres différents entre FR et EN ({nom}) : {sorted((na - nb).elements())} / {sorted((nb - na).elements())}")
    if q["type"] == "calcul" and not q["calcul"]:
        E.append("calcul : il manque la ligne « = expression => valeur »")
    if q["calcul"]:
        try:
            exp, v = (x.strip() for x in q["calcul"].split("=>"))
            r, v = evaluer(exp), float(v)
            dec = len(str(v).split(".")[1]) if "." in str(v) and not str(v).endswith(".0") else 0
            if abs(r - v) > 0.5 * 10 ** -dec + 1e-9:
                E.append(f"calcul : {exp} = {r:.4f}, pas {v}")
            cle = f"{v:.6f}".rstrip("0").rstrip(".")
            for g in ("fr", "en"):
                if q[g]["bon"] and cle not in {str(float(x)).rstrip("0").rstrip(".") if "." in x else x for x in nombres(q[g]["bon"][0], g)}:
                    E.append(f"calcul : {cle} n'est pas dans la bonne réponse {g.upper()}")
        except Exception as e:  # noqa: BLE001
            E.append(f"calcul illisible : {q['calcul']} ({e})")
    cites, connu = "", False
    for genre, code, arts in sources_de(q["source"]):
        if genre == "loi" and code not in sources["lois"]:
            E.append(f"source inconnue : {code}")
        elif genre == "page" and code not in sources["pages"]:
            E.append(f"source inconnue : {code}")
        elif copies and genre in ("loi", "cnb", "fiche"):
            for a in arts or [None]:
                t = copies.texte(genre, code, a)
                if t is None:
                    E.append(f"introuvable dans les textes officiels : {code} {a or ''}")
                else:
                    cites, connu = cites + " " + t, True
    if connu and fr["bon"] and q["type"] in ("regle", "cas"):
        manquants = sorted(set(nombres(fr["bon"][0], "fr")) - nombres_du_texte(cites) - set(nombres(fr["q"], "fr")))
        if manquants:
            A.append(f"nombre de la bonne réponse absent des articles cités : {manquants}")
    return E, A


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    copies = None
    if "--copies" in a:
        i = a.index("--copies")
        copies = Copies(a[i + 1])
        del a[i:i + 2]
    elif os.environ.get("COPIES"):
        copies = Copies(os.environ["COPIES"])
    M, S = lire_matieres(), lire_sources()
    attendu = {f"{b}{t}": v["n"] for b, m in M.items() for t, v in m["themes"].items()}
    voulus = [x for x in attendu if not a or x in a or x[:3] in a]
    toutes, erreurs, avis = {}, 0, 0
    for x in attendu:
        f = DOSSIER / f"{x}.md"
        if f.exists():
            toutes[x] = lire(f)
    index = [(q, mots(q["fr"]["q"] + " " + " ".join(q["fr"]["bon"]))) for x in toutes for q in toutes[x][0]]
    vus = Counter(q["id"] for q, _ in index)
    for x in voulus:
        if x not in toutes:
            print(f"{x} : fichier absent ({attendu[x]} questions attendues)")
            erreurs += 1
            continue
        Q, forme = toutes[x]
        lignes = [f"  ERREUR {e}" for e in forme]
        for i, q in enumerate(Q, 1):
            E, A = controler(q, S, copies)
            if q["matiere"] != x or q["rang"] != i:
                E.append(f"numéro attendu : {x}-{i:03d}")
            if vus[q["id"]] > 1:
                E.append("numéro en double")
            lignes += [f"  ERREUR {q['id']} {e}" for e in E] + [f"  à voir {q['id']} {e}" for e in A]
        for q, m in [(q, m) for q, m in index if q["matiere"] == x]:
            for r, n in index:
                if q["id"] < r["id"] or r["matiere"] != x and q["id"] != r["id"]:
                    if m and n and len(m & n) / len(m | n) > 0.55:
                        lignes.append(f"  à voir {q['id']} ressemble à {r['id']}")
        if len(Q) != attendu[x]:
            lignes.append(f"  ERREUR {len(Q)} questions, {attendu[x]} attendues")
        complets = [q for q in Q if len(q["fr"]["bon"]) == 1 and len(q["fr"]["faux"]) == 3]
        longue = sum(len(q["fr"]["bon"][0]) > 1.15 * max(map(len, q["fr"]["faux"])) for q in complets)
        if complets and longue / len(complets) > 0.33:
            lignes.append(f"  ERREUR la bonne réponse est nettement la plus longue dans {longue} questions sur {len(complets)} (maximum 33 %)")
        for g in ("fr", "en"):  # deviner « la plus longue » ne doit pas marcher
            seule = [(q["id"], (m := sorted(map(len, q[g]["bon"] + q[g]["faux"])))[-1] - m[-2], len(q[g]["bon"][0]) == m[-1]) for q in complets
                     if not all(valeur(c, g) is not None for c in q[g]["bon"] + q[g]["faux"])]
            seule = [x for x in seule if x[1]]
            bonnes = sorted((x for x in seule if x[2]), key=lambda x: -x[1])
            if len(seule) >= 8 and len(bonnes) / len(seule) > 0.45:
                trop = len(bonnes) - int(0.45 * len(seule))
                lignes.append(f"  ERREUR {g} : la bonne réponse est la plus longue {len(bonnes)} fois sur {len(seule)} (maximum 45 %, au moins {trop} à raccourcir, ou un mauvais choix à allonger) : " + " ".join(f"{i[-3:]}(+{d})" for i, d, _ in bonnes))
        rangs = Counter()
        for q in complets:
            v = [valeur(c, "fr") for c in q["fr"]["bon"] + q["fr"]["faux"]]
            if None not in v and len(set(v)) == 4:
                rangs[sorted(v).index(v[0]) + 1] += 1
        if sum(rangs.values()) >= 8 and max(rangs.values()) / sum(rangs.values()) > 0.45:
            lignes.append(f"  ERREUR choix chiffrés : la bonne réponse tombe trop souvent au même rang {dict(sorted(rangs.items()))}")
        ne, na = sum("ERREUR" in l for l in lignes), sum("à voir" in l for l in lignes)
        erreurs, avis = erreurs + ne, avis + na
        types = Counter(q["type"] for q in Q)
        print(f"{x} : {len(Q)}/{attendu[x]} questions, {ne} erreurs, {na} avis | {dict(types)} | rangs des choix chiffrés {dict(sorted(rangs.items()))}")
        print("\n".join(lignes)) if lignes else None
    total = sum(len(toutes[x][0]) for x in toutes)
    print(f"Total : {total} questions écrites, {erreurs} erreurs, {avis} avis" + ("" if copies else " (articles non vérifiés : ajouter --copies)"))
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
