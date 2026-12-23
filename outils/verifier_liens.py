#!/usr/bin/env python3
"""Vérifie les liens externes du guide et du pré-examen : la page répond, et l'article visé existe sur LégisQuébec.

Usage : python outils/verifier_liens.py [dossier de cache]

Les pages lues sont gardées dans le cache : une deuxième passe ne redemande que les liens nouveaux ou en échec.
Certains sites refusent les robots (403, ou aucune réponse de canada.ca) : ces liens sont listés à part, à ouvrir à la main.
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.gettempdir()) / "guide-liens"
NAVIGATEUR = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0 Safari/537.36"



def recueillir():
    """{page: {ancres}} pour tout ce que les deux langues citent."""
    pages = {}
    for f in sorted((RACINE / "contenu").glob("*/*.md")):
        for url in re.findall(r"\]\((https?://[^)\s]+)\)", f.read_text(encoding="utf-8")):
            page, _, ancre = url.partition("#")
            pages.setdefault(page, set()).update({ancre} if ancre else set())
    for f in (RACINE / "pre-examen/index.html", RACINE / "en/practice-exam/index.html"):
        page_html = f.read_text(encoding="utf-8") if f.exists() else ""
        banque = re.search(r'id="banque">(.*?)</script>', page_html, re.S)
        for url in {u for q in json.loads(banque[1])["questions"] for _, u, _ in q["s"]} | set(re.findall(r'<a [^>]*href="([^"]+)"', page_html)) if banque else ():
            if url.startswith("http") and "${" not in url:
                page, _, ancre = html.unescape(url).partition("#")
                pages.setdefault(page, set()).update({ancre} if ancre else set())
    table = RACINE / "gabarit" / "liens-en.json"
    if table.exists():
        for en in json.loads(table.read_text(encoding="utf-8")).values():
            if en:
                pages.setdefault(en, set())
    return pages


def lire(page):
    garde = CACHE / (hashlib.sha1(page.encode()).hexdigest() + ".html")
    lent = "legisquebec" in page
    complete = 20_000 if lent else 1  # LégisQuébec renvoie parfois une page d'attente : elle ne compte pas
    if garde.exists() and garde.stat().st_size >= complete:
        return page, "200", garde.read_bytes()
    r = subprocess.run(["curl", "-s", "-L", "-m", "120" if lent else "25", "-A", NAVIGATEUR, "-w", "\n%{http_code}", page], capture_output=True)
    corps, _, code = r.stdout.rpartition(b"\n")
    code = code.decode()
    if code == "200" and len(corps) < complete:
        code = "page incomplète"
    if code == "200":
        garde.write_bytes(corps)
    return page, code, corps


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    pages = recueillir()
    echecs, refus = [], []
    with ThreadPoolExecutor(8) as groupe:
        for page, code, corps in groupe.map(lire, pages):
            if code in ("403", "429") or (code == "000" and "canada.ca/" in page):
                refus.append(page)
                continue
            if code != "200":
                echecs.append(f"{code}  {page}")
                continue
            for a in sorted(pages[page]):
                if f'id="{a}"'.encode() not in corps and f'name="{a}"'.encode() not in corps:
                    echecs.append(f"ancre absente  {page}#{a}")
    print(f"{len(pages)} pages, {sum(map(len, pages.values()))} articles visés, {len(echecs)} problèmes, {len(refus)} sites qui refusent les robots")
    for x in echecs:
        print("  PROBLÈME ", x)
    for x in refus:
        print("  À OUVRIR À LA MAIN ", x)
    return bool(echecs)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
