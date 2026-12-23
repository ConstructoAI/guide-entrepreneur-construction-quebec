#!/usr/bin/env python3
"""Fabrique les modèles Word à partir de la section 15, dans les deux langues.

  contenu/fr/15-modeles.md  ->  modeles/fr/*.docx
  contenu/en/15-modeles.md  ->  modeles/en/*.docx

Le texte vient seulement du Markdown : on corrige le chapitre, puis on relance ce script.
Un fichier dont le texte n'a pas changé n'est pas réécrit.

Usage :  python outils/modeles_word.py
Besoin : pip install python-docx markdown
"""
import datetime
import io
import re
import sys
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
from construire import SITE, VERIFIE_LE, typo_en, typo_fr  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
MARINE, BLEU, ENCRE = RGBColor(0x00, 0x20, 0x50), RGBColor(0x00, 0x5A, 0x9E), RGBColor(0x1C, 0x2B, 0x42)
LARGEUR = 6.8  # pouces utiles sur une page de format lettre
POLICE = "Calibri"
ENTENTES = {"bid", "renovation-contract", "change-order", "subcontract", "release"}  # version française à remettre d'abord
A_LA_MAIN = {"journal-chantier", "site-log"}  # formulaires remplis au chantier : deux lignes vides de plus par tableau

AVIS = (
    ("À lire, puis à supprimer",
     ["Remplacez chaque passage entre crochets et retirez ce qui ne s'applique pas.",
      "Ce modèle donne une base générale, vérifiée le {date}. Faites-le relire par un avocat avant de l'utiliser.",
      "Gratuit, une gracieuseté de Constructo AI. Guide complet : {site}"]),
    ("Read this, then delete it",
     ["Replace each passage in square brackets and remove whatever does not apply.",
      "This template is a general base, checked on {date}. Have a lawyer review it before you use it.",
      "If you prepare this document in advance, give the other party the French version first.",
      "Free, courtesy of Constructo AI. Full guide: {site}"]),
)


def element(nom, **attributs):
    e = OxmlElement(nom)
    for k, v in attributs.items():
        e.set(qn("w:" + k), str(v))
    return e


def fond(proprietes, couleur):
    proprietes.append(element("w:shd", val="clear", color="auto", fill=couleur))


def ecrire(par, texte, g, gras=False, couleur=None):
    """Texte avec **gras** ; les passages à remplir, entre crochets, reçoivent un fond bleu pâle."""
    texte = re.sub(r"</?sup>", "", (typo_fr, typo_en)[g](texte))
    for i, partie in enumerate(texte.split("**")):
        for bout in re.split(r"(\[[^\]]*\]|☐)", partie):
            if not bout:
                continue
            r = par.add_run(bout)
            r.bold = True if gras or i % 2 else None
            if couleur is not None:
                r.font.color.rgb = couleur
            if bout.startswith("["):
                fond(r._r.get_or_add_rPr(), "DCEBFA")
            elif bout == "☐":
                r.font.name = "Segoe UI Symbol"
                r._r.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Segoe UI Symbol")


def cellules(ligne):
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def bordures(table, couleur="B9C6D8"):
    b = element("w:tblBorders")
    for cote in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b.append(element(f"w:{cote}", val="single", sz=4, space=0, color=couleur))
    table._tbl.tblPr.append(b)
    marges = element("w:tblCellMar")
    for cote, w in (("top", 40), ("left", 100), ("bottom", 40), ("right", 100)):
        marges.append(element(f"w:{cote}", w=w, type="dxa"))
    table._tbl.tblPr.append(marges)


def largeurs(rangees, tete, droite):
    """Largeur de chaque colonne selon son texte le plus long, dans des limites raisonnables."""
    if not any(tete):
        return [2.1, LARGEUR - 2.1]
    if "Signature" in tete:
        return [1.5, 2.1, 2.2, 1.0]
    poids = []
    for i in range(len(tete)):
        long = max(len(re.sub(r"[*\[\]]", "", r[i])) for r in rangees)
        if any("[description" in r[i] for r in rangees):
            long = max(long, 28)
        poids.append(min(max(long, 11 if droite[i] else 5), 44))
    return [LARGEUR * p / sum(poids) for p in poids]


def tableau(doc, lignes, g, vides=0):
    rangees = [cellules(l) for l in lignes]
    tete, droite, corps = rangees[0], [c.endswith(":") for c in rangees[1]], rangees[2:]
    fiche, signatures = not any(tete), "Signature" in tete
    if not fiche and not signatures:
        corps += [[""] * len(tete)] * vides
    contenu = corps if fiche else [tete] + corps
    t = doc.add_table(rows=len(contenu), cols=len(tete))
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    bordures(t)
    larg = largeurs(contenu, tete, droite)
    for i, r in enumerate(contenu):
        en_tete = i == 0 and not fiche
        total = not en_tete and all(re.fullmatch(r"\*\*.*\*\*|", c) for c in r) and any(r)
        rang = t.rows[i]
        rang._tr.get_or_add_trPr().append(element("w:cantSplit"))
        if en_tete:
            rang._tr.get_or_add_trPr().append(element("w:tblHeader"))
        if signatures and not en_tete:
            rang.height, rang.height_rule = Inches(0.42), WD_ROW_HEIGHT_RULE.AT_LEAST
        for j, texte in enumerate(r):
            c = rang.cells[j]
            c.width = Inches(larg[j])
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            if droite[j]:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if i < len(contenu) - 1 and len(contenu) <= 8:
                p.paragraph_format.keep_with_next = True  # un petit tableau ne se coupe pas entre deux pages
            nom = fiche and j == 0
            ecrire(p, texte, g, gras=en_tete or nom, couleur=RGBColor(255, 255, 255) if en_tete else MARINE if nom or total else None)
            if en_tete or total or nom:
                fond(c._tc.get_or_add_tcPr(), "002050" if en_tete else "EAF4FD")
    esp = doc.add_paragraph()
    esp.paragraph_format.space_after = Pt(0)
    esp.paragraph_format.line_spacing = Pt(7)


def champ(par, code):
    for genre, texte in (("begin", None), (None, code), ("separate", None), ("t", "1"), ("end", None)):
        r = par.add_run()
        r.font.size, r.font.color.rgb = Pt(9), RGBColor(0x5A, 0x69, 0x80)
        if genre == "t":
            r.text = texte
        elif genre:
            r._r.append(element("w:fldChar", fldCharType=genre))
        else:
            i = element("w:instrText")
            i.set(qn("xml:space"), "preserve")
            i.text = f" {texte} "
            r._r.append(i)


def nouveau(titre, g):
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches((8.5 - LARGEUR) / 2)
    s.top_margin, s.bottom_margin = Inches(0.65), Inches(0.7)

    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size, normal.font.color.rgb = POLICE, Pt(10.5), ENCRE
    normal.paragraph_format.space_after, normal.paragraph_format.line_spacing = Pt(6), 1.1
    rpr = normal.element.get_or_add_rPr()
    rpr.rFonts.set(qn("w:eastAsia"), POLICE)
    langue = ("fr-CA", "en-CA")[g]
    for l in doc.styles.element.iter(qn("w:lang")):
        l.set(qn("w:val"), langue)
    rpr.append(element("w:lang", val=langue))
    for nom, taille, avant, apres in (("Title", 25, 4, 7), ("Heading 2", 13, 10, 3)):
        st = doc.styles[nom]
        st.font.name, st.font.size, st.font.bold, st.font.color.rgb = POLICE, Pt(taille), True, MARINE
        fontes = st.element.get_or_add_rPr().rFonts
        for a in list(fontes.attrib):
            if a.endswith("Theme"):
                del fontes.attrib[a]
        for a in ("ascii", "hAnsi", "eastAsia", "cs"):
            fontes.set(qn("w:" + a), POLICE)
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(avant), Pt(apres)
        st.paragraph_format.keep_with_next = True
    bord = doc.styles["Title"].element.get_or_add_pPr()
    for ancien in bord.findall(qn("w:pBdr")):
        bord.remove(ancien)
    b = element("w:pBdr")
    b.append(element("w:bottom", val="single", sz=18, space=6, color="F97316"))
    bord.insert_element_before(b, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:contextualSpacing", "w:jc", "w:outlineLvl")
    doc.styles["List Bullet"].paragraph_format.space_after = Pt(3)

    p = s.footer.paragraphs[0]
    p.style.paragraph_format.tab_stops.clear_all()
    p.paragraph_format.tab_stops.add_tab_stop(Inches(LARGEUR), WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(re.sub(r"</?sup>", "", (typo_fr, typo_en)[g](titre)) + "\tPage ")
    r.font.size, r.font.color.rgb = Pt(9), RGBColor(0x5A, 0x69, 0x80)
    champ(p, "PAGE")
    r = p.add_run((" de ", " of ")[g])
    r.font.size, r.font.color.rgb = Pt(9), RGBColor(0x5A, 0x69, 0x80)
    champ(p, "NUMPAGES")

    c = doc.core_properties
    c.title, c.author, c.language = titre, "Constructo AI", langue
    c.comments = ("Modèle gratuit, à faire valider par un avocat.", "Free template, to be reviewed by a lawyer.")[g]
    c.created = c.modified = datetime.datetime(2026, 12, 22)
    c.last_modified_by = "Constructo AI"
    return doc


def avis(doc, g, fichier):
    titre, lignes = AVIS[g]
    if g and fichier not in ENTENTES:
        lignes = [l for l in lignes if "French version" not in l]
    t = doc.add_table(rows=1, cols=1)
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    bordures(t, "0078D4")
    c = t.rows[0].cells[0]
    c.width = Inches(LARGEUR)
    fond(c._tc.get_or_add_tcPr(), "F4F8FC")
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    ecrire(p, titre, g, gras=True, couleur=BLEU)
    for l in lignes:
        p = c.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        ecrire(p, l.format(date=VERIFIE_LE[g], site=(SITE + ("", "en/")[g]).split("//")[1].rstrip("/")), g)
        for r in p.runs:
            r.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def modele(titre, corps, g, fichier):
    doc = nouveau(titre, g)
    avis(doc, g, fichier)
    if not corps.lstrip().startswith(("[Ville]", "[City]")):  # une lettre commence par la date, sans titre
        doc.add_paragraph((typo_fr, typo_en)[g](titre), style="Title")
    lignes, i = corps.strip().split("\n"), 0
    while i < len(lignes):
        l = lignes[i].rstrip()
        if l.startswith("|"):
            j = i
            while j < len(lignes) and lignes[j].startswith("|"):
                j += 1
            tableau(doc, lignes[i:j], g, 2 if fichier in A_LA_MAIN else 0)
            i = j
            continue
        suivante = next((x for x in lignes[i + 1:] if x.strip()), "")
        if l.startswith("#### "):
            ecrire(doc.add_paragraph(style="Heading 2"), l[5:], g)
        elif l.startswith("- ☐ "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Inches(0.28), Inches(-0.28)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.tab_stops.add_tab_stop(Inches(0.28))
            ecrire(p, "☐\t" + l[4:], g)
        elif l.startswith("- "):
            ecrire(doc.add_paragraph(style="List Bullet"), l[2:], g)
        elif l.strip():
            ecrire(doc.add_paragraph(), l, g)
        if l.strip() and suivante.startswith("|"):  # le texte reste avec le tableau qu'il annonce
            doc.paragraphs[-1].paragraph_format.keep_with_next = True
            if l.startswith("- "):
                doc.paragraphs[-1].paragraph_format.space_after = Pt(8)
        i += 1
    return doc


def parties(octets):
    with zipfile.ZipFile(io.BytesIO(octets)) as z:
        return {n: z.read(n) for n in z.namelist()}


def main():
    ecrits = inchanges = 0
    attendus = set()
    for g, langue in enumerate(("fr", "en")):
        source = (RACINE / "contenu" / langue / "15-modeles.md").read_text(encoding="utf-8")
        dossier = RACINE / "modeles" / langue
        dossier.mkdir(parents=True, exist_ok=True)
        for m in re.finditer(r"^:::modele ([^|\n]+?) \| ([\w-]+)\n(.*?)^:::[ \t]*$", source, flags=re.S | re.M):
            tampon = io.BytesIO()
            modele(m.group(1).strip(), m.group(3), g, m.group(2)).save(tampon)
            f = dossier / (m.group(2) + ".docx")
            attendus.add(f)
            if f.exists() and parties(f.read_bytes()) == parties(tampon.getvalue()):
                inchanges += 1
                continue
            f.write_bytes(tampon.getvalue())
            ecrits += 1
    orphelins = sorted(str(f.relative_to(RACINE)) for f in (RACINE / "modeles").rglob("*.docx") if f not in attendus)
    print(f"{ecrits} fichiers écrits, {inchanges} inchangés" + (f" ; sans modèle correspondant : {orphelins}" if orphelins else ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
