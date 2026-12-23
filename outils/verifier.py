#!/usr/bin/env python3
"""Compare le français et l'anglais, chapitre par chapitre.

Usage : python outils/verifier.py            tous les chapitres
        python outils/verifier.py 01 06      seulement ceux-là

Signale : sous-titres, tableaux, cases, encadrés, figures et liens qui ne se correspondent pas ;
nombres présents dans une langue et absents de l'autre ; mots français restés dans l'anglais ;
phrases trop longues. Code de sortie 1 si la structure, un lien ou un nombre diffère.
"""
import re
import sys
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")
LIEN = re.compile(r"\]\(((?:[^()\s]|\([^()]*\))+)\)")
FRANCAIS = re.compile(r"(?i)\b(les|des|une|avec|dans|pour|vous|votre|est|sont|aux|chaque|selon|entrepreneur général|chantier|travaux|soumission)\b")
NOMS_PROPRES = re.compile(r"«[^»]*»|\"[^\"]*\"|“[^”]*”|\([^)]*\)|\*[^*]*\*")
TOLERES = {"Entreprise", "Soutien au travail autonome", "Attestation de Revenu"}


def signature(texte):
    """La suite des éléments de structure, dans l'ordre."""
    s = []
    for l in texte.splitlines():
        if l.startswith("## "): s.append("titre")
        elif l.startswith("### "): s.append("sous-titre")
        elif m := re.match(r":::(\w+)(?: ([\w-]+) \|)?", l):
            s.append(f":::{m.group(1)}" + (f" {m.group(2)}" if m.group(1) == "figure" else ""))
        elif l.strip() == ":::": s.append(":::")
        elif l.startswith("- [ ]"): s.append("case")
        elif re.match(r"\|\s*:?-{3}", l): s.append(f"tableau {l.count('|') - 1} {l.count('---:')}")
        elif l.startswith("|"): s.append("rangée")
        elif re.match(r"- ", l): s.append("puce")
        elif re.match(r"\d+\. ", l): s.append("numéro")
        elif l.strip(): s.append("texte")
    return s


def nombres(texte, langue):
    """Les nombres du texte, sans les adresses, ramenés à une même écriture."""
    t = LIEN.sub("]", texte)
    t = re.sub(r"\b(\d)(?:er|re|e|st|nd|rd|th)\b", r"\1", t)
    t = re.sub(r"⟦[^⟧]*⟧", "", t)
    tels = re.findall(r"\b(?:1[  ])?\d{3}[  ]\d{3}[-‑]\d{4}\b", t)  # un numéro de téléphone s'écrit pareil dans les deux langues
    t = re.sub(r"\b(?:1[  ])?\d{3}[  ]\d{3}[-‑]\d{4}\b", "", t)
    if langue == "en":
        t = re.sub(r"\b(\d{1,2}) p\.m\.", lambda m: str(int(m.group(1)) % 12 + 12), t)
    if langue == "fr":
        t = re.sub(r"(?<=\d)[   ](?=\d{3}(?!\d))", "", t)
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    else:
        t = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", t)
    n = Counter("tél. " + re.sub(r"\D", "", x) for x in tels)
    for x in re.findall(r"\d+(?:\.\d+)?", t):
        n[x.rstrip("0").rstrip(".") if "." in x else x] += 1
    return n


def verifier(num):
    f = next((RACINE / "contenu/fr").glob(f"{num}-*.md"), None)
    e = next((RACINE / "contenu/en").glob(f"{num}-*.md"), None)
    if not f or not e:
        print(f"{num} : {'anglais' if f else 'français'} absent")
        return False
    a, b = f.read_text(encoding="utf-8"), e.read_text(encoding="utf-8")
    ecarts, notes = [], []
    if f.name != e.name: ecarts.append(f"noms différents : {f.name} / {e.name}")
    sa, sb = signature(a), signature(b)
    if sa != sb:
        i = next((k for k, (x, y) in enumerate(zip(sa, sb)) if x != y), min(len(sa), len(sb)))
        ecarts.append(f"structure différente à l'élément {i} : {sa[max(0,i-2):i+3]} / {sb[max(0,i-2):i+3]}")
    la, lb = Counter(LIEN.findall(a)), Counter(LIEN.findall(b))
    for u in (la - lb): ecarts.append(f"lien absent en anglais : {u}")
    for u in (lb - la): ecarts.append(f"lien absent en français : {u}")
    na, nb = nombres(a, "fr"), nombres(b, "en")
    if d := na - nb: ecarts.append("nombres seulement en français : " + ", ".join(f"{k}×{v}" for k, v in d.items()))
    if d := nb - na: ecarts.append("nombres seulement en anglais : " + ", ".join(f"{k}×{v}" for k, v in d.items()))
    for i, l in enumerate(b.splitlines(), 1):
        nu = NOMS_PROPRES.sub(" ", LIEN.sub("]", re.sub(r'<span lang="fr">[^<]*</span>', "", l)))
        nu = re.sub(r"\b(?:1 )?\d{3} \d{3}-\d{4}\b", "", nu)  # téléphones
        m = {x.lower() for x in FRANCAIS.findall(nu)}
        if len(m) >= 2: notes.append(f"français possible, anglais ligne {i} : {l[:110]}")
        if re.search(r"\d\s?\$(?!\d)|\d \d{3}\b(?! \w*\d)", nu) and not re.search(r"\d{3} \d{3} \d{4}", nu):
            notes.append(f"nombre écrit à la française, ligne {i} : {l[:110]}")
    for nom, t in (("fr", a), ("en", b)):
        for i, l in enumerate(t.splitlines(), 1):
            if l.startswith(("|", ":::figure")): continue
            nu = re.sub(r"[*\[\]]", "", LIEN.sub("]", l))
            for p in re.split(r"(?<=[.!?:])\s+", nu):
                if len(p.split()) > 32: notes.append(f"phrase de {len(p.split())} mots, {nom} ligne {i} : {p[:90]}…")
    print(f"{num} : {'conforme' if not ecarts else 'ÉCARTS'} ({len(sa)} éléments, {sum(la.values())} liens, {sum(na.values())} nombres)")
    for x in ecarts: print("   ✗", x)
    for x in notes: print("   ·", x)
    return not ecarts


if __name__ == "__main__":
    nums = sys.argv[1:] or sorted({p.name[:2] for p in (RACINE / "contenu").glob("??/*.md")})
    sys.exit(0 if all([verifier(n) for n in nums]) else 1)
