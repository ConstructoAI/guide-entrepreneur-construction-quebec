#!/usr/bin/env python3
"""Trouve la page anglaise de chaque adresse française du guide et du pré-examen, et l'écrit dans gabarit/liens-en.json.

Usage : python outils/liens_anglais.py          cherche seulement les adresses nouvelles
        python outils/liens_anglais.py --tout   recommence pour toutes les adresses

Une valeur vide ("") veut dire : page offerte en français seulement. Le guide anglais l'indique alors.
On peut corriger le fichier à la main : une adresse déjà présente n'est pas modifiée.
LégisQuébec n'y figure pas : construire.py en déduit l'adresse anglaise.
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path
from urllib.parse import urljoin

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / "gabarit" / "liens-en.json"
NAVIGATEUR = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0 Safari/537.36"


def lire(url):
    r = subprocess.run(["curl", "-s", "-L", "-m", "20", "-A", NAVIGATEUR, "-w", "\n%{http_code} %{url_effective} %{content_type}", url], capture_output=True)
    page, _, fin = r.stdout.decode("utf-8", "replace").rpartition("\n")
    code, arrivee, genre = (fin.split(" ", 2) + ["", ""])[:3]
    return code, arrivee, genre, page


def chercher(url):
    if re.search(r"\.(pdf|jpg|png)(\?|$)", url, re.I) or "/pdf_encrypte/" in url:
        return url, "", "fichier"
    code, arrivee, _, page = lire(url)
    if code != "200":
        return url, None, f"HTTP {code}"
    candidats = []
    for balise in re.findall(r"<(?:link|a)\b[^>]*>", page):
        if re.search(r'hreflang="en', balise, re.I) and (h := re.search(r'href="([^"]+)"', balise)):
            candidats.append(urljoin(arrivee, unescape(h.group(1))))
    if "ccq.org/fr-CA" in arrivee:
        candidats.append(arrivee.replace("/fr-CA", "/en"))
    for c in candidats:
        c = c.split("#")[0]
        if c.rstrip("/") == arrivee.split("#")[0].rstrip("/"):
            continue
        code, arrivee_en, _, page_en = lire(c)
        titre = re.sub(r"\s+", " ", unescape((re.search(r"<title[^>]*>(.*?)</title>", page_en, re.S) or [0, ""])[1])).strip()
        langue = (re.search(r"<html[^>]*\blang=[\"']?([a-z]{2})", page_en, re.I) or [0, "?"])[1]
        if code == "200" and langue.lower() == "en" and not re.search(r"not found|introuvable|404", titre, re.I):
            return url, arrivee_en, titre[:90]
    return url, "", "aucune page anglaise"


def main():
    connus = {} if "--tout" in sys.argv or not FICHIER.exists() else json.loads(FICHIER.read_text(encoding="utf-8"))
    adresses = set()
    for f in (RACINE / "contenu").glob("*/*.md"):
        adresses |= {u.split("#")[0] for u in re.findall(r"\]\((https?://[^)\s]+)\)", f.read_text(encoding="utf-8"))}
    for f in (RACINE / "contenu/examen/sources.json", RACINE / "gabarit/examen/page.html"):
        adresses |= {u.split("#")[0] for u in re.findall(r'"(https?://[^"]+)"', f.read_text(encoding="utf-8")) if "//github.com/" not in u and "//constructoai.ca" not in u}
    nouvelles = sorted(u for u in adresses if u not in connus and "legisquebec.gouv.qc.ca" not in u)
    with ThreadPoolExecutor(10) as groupe:
        for url, en, note in groupe.map(chercher, nouvelles):
            if en is None:
                print(f"À REVOIR  {url}  ({note})")
                continue
            connus[url] = en
            print(f"{'anglais ' if en else 'français'}  {url}\n          -> {en or '(rien)'}  [{note}]")
    FICHIER.write_text(json.dumps(dict(sorted(connus.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(nouvelles)} adresses cherchées, {sum(bool(v) for v in connus.values())} pages anglaises sur {len(connus)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
