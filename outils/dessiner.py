#!/usr/bin/env python3
"""Redessine les graphiques calculés du guide. À relancer quand un chiffre change ici."""
from pathlib import Path

FIGURES = Path(__file__).resolve().parent.parent / "gabarit" / "figures"


def ecrire(nom, lignes):
    (FIGURES / nom).write_text("\n".join(lignes) + "\n", encoding="utf-8", newline="\n")


# Taux de l'employeur, compagnon charpentier-menuisier, résidentiel léger. À revoir chaque 1er janvier et à chaque hausse de la convention.
PAIE = dict(
    salaire=45.76, conges=0.13, retraite=5.21, medic=2.93, taxe_assurance=0.09975, equipement=0.65,
    rrq=0.063, exemption_rrq=67.30, assurance_emploi=0.0129 * 1.4, rqap=0.00602, fss=0.0165, prelevement=0.0075,
    cnesst=0.0682 + 0.00044, plafond_cnesst=106000 / 52.14, avantage_imposable=2.815,
    aecq=0.03, indemnisation=0.02, formation=0.20, sectorielle=0.043,
)


def cout_horaire(p, heures=40):
    """Méthode des exemples de paie de l'APCHQ : elle redonne 74,76 $ pour l'exemple « lourd » du 26 avril 2026."""
    base = p["salaire"] * heures
    paye = base * (1 + p["conges"])
    imposable = paye + p["avantage_imposable"] * heures
    cotisations = ((imposable - p["exemption_rrq"]) * p["rrq"] + paye * (p["assurance_emploi"] + p["rqap"] + p["prelevement"])
                   + imposable * p["fss"] + min(imposable, p["plafond_cnesst"]) * p["cnesst"]) / heures
    assurance = p["medic"] * (1 + p["taxe_assurance"])
    return [p["salaire"], p["salaire"] * p["conges"], cotisations, p["retraite"] + assurance,
            p["equipement"] + p["aecq"] + p["indemnisation"] + p["formation"] + p["sectorielle"]]


def salaire():
    """Coût d'une heure à compter du 1er janvier 2027."""
    lourd = dict(PAIE, salaire=49.61, taxe_assurance=0.09, assurance_emploi=0.013 * 1.4, cnesst=0.0608, plafond_cnesst=1975.46, avantage_imposable=2.79)
    assert round(sum(cout_horaire(lourd)), 2) == 74.76, "la méthode ne redonne plus l'exemple publié"
    # Section 3 : salaire et retraite du 25 avril 2027, avec l'assurance de 2026 (2,93 $) puis celle de l'entente de 2025 (3,31 $)
    avril = dict(PAIE, salaire=48.28, retraite=5.47)
    assert [round(sum(cout_horaire(dict(avril, medic=m))), 2) for m in (2.93, 3.31)] == [73.86, 74.28], "corriger l'encadré du 25 avril 2027, à la section 3"
    noms = [
        ("Salaire de base", "Base wage", "#0078d4", "#fff"),
        ("Vacances et jours fériés (13 %)", "Vacation and holidays (13%)", "#6cb8f6", "#00102a"),
        ("Cotisations : RRQ, assurance-emploi, RQAP, FSS, CNESST, CCQ", "Contributions: QPP, EI, QPIP, HSF, CNESST, CCQ", "#f97316", "#00102a"),
        ("Retraite et assurance collective", "Pension and group insurance", "#fdba74", "#00102a"),
        ("Équipement de sécurité et fonds divers", "Safety gear and various funds", "#94a3b8", "#00102a"),
    ]
    valeurs = cout_horaire(PAIE)
    total = sum(valeurs)
    assert abs(sum(round(v, 2) for v in valeurs) - round(total, 2)) < 0.011, "les parts arrondies ne donnent plus le total"
    fr = lambda v: f"{v:.2f} $".replace(".", ",")
    en = lambda v: f"${v:.2f}"
    legende_fr = ", ".join(f"{n[0]} {fr(v)}" for n, v in zip(noms, valeurs))
    legende_en = ", ".join(f"{n[1]} {en(v)}" for n, v in zip(noms, valeurs))
    o = [f'<div class="pile" role="img" aria-label="⟦Coût d\'une heure de travail, total {fr(total)} : {legende_fr}|Cost of one hour of work, total {en(total)}: {legende_en}⟧">']
    for (_, _, fond, encre), v in zip(noms, valeurs):
        o.append(f'<i style="width:{v / total * 100:.2f}%;background:{fond};color:{encre}">' + (f"⟦{fr(v)}|{en(v)}⟧" if v > 8 else "") + "</i>")
    o.append('</div>\n<div class="pile-l">')
    for (a, b, fond, _), v in zip(noms, valeurs):
        o.append(f'<div><i style="background:{fond}"></i><span>⟦{a}|{b}⟧</span><b>⟦{fr(v)}|{en(v)}⟧</b></div>')
    o.append(f'<div class="total"><i></i><span>⟦Coût total d\'une heure|Total cost of one hour⟧</span><b>⟦{fr(total)}|{en(total)}⟧</b></div>')
    ecrire("salaire.html", o + ["</div>"])
    print("coût d'une heure :", round(total, 2))


def infractions():
    """Infractions relevées par la CCQ en 2025 : rapport d'activité 2025, p. 24 (total 7 078)."""
    d = [("Sans certificat de compétence", "No competency certificate", 3821), ("Sans licence RBQ", "No RBQ licence", 964), ("Ratio ou apprenti laissé seul", "Ratio, or apprentice left alone", 792),
         ("Entreprise non enregistrée", "Company not registered", 681), ("Mauvais métier", "Wrong trade", 545), ("Autres", "Other", 102 + 10 + 6 + 157)]
    assert sum(v for *_, v in d) == 7078
    haut = max(v for *_, v in d) * 1.0
    fr = lambda v: f"{v:,}".replace(",", " ")
    o = ['<div class="barres" role="img" aria-label="⟦Infractions relevées par la CCQ en 2025 : ' + ", ".join(f"{a} {fr(v)}" for a, _, v in d) + "|Offences found by the CCQ in 2025: " + ", ".join(f"{b} {v:,}" for _, b, v in d) + '⟧">']
    for a, b, v in d:
        largeur = v / haut * 86
        o.append(f'<b>⟦{a}|{b}⟧</b><span class="rail"><i style="left:0;width:{largeur:.2f}%"></i><em style="left:{largeur:.2f}%">⟦{fr(v)}|{v:,}⟧</em></span>')
    ecrire("infractions.html", o + ["</div>"])


def permis():
    """Délai médian d'un permis de construction neuve, 2017 à 2024 : étude IDU, APCHQ, ACQ, CORPIQ et Volume Dix, juin 2026, p. 5."""
    d = [("Laval", 155), ("Montréal", 132), ("Québec", 68), ("Granby", 48), ("Gatineau", 37), ("Sherbrooke", 15)]
    haut = max(v for _, v in d)
    o = ['<div class="barres" role="img" aria-label="⟦Délai médian en jours pour un permis de construction neuve : ' + ", ".join(f"{a} {v}" for a, v in d) + "|Median number of days to get a permit for new construction: " + ", ".join(f"{a} {v}" for a, v in d) + '⟧">']
    for a, v in d:
        largeur = v / haut * 84
        o.append(f'<b>{a}</b><span class="rail"><i style="left:0;width:{largeur:.2f}%"></i><em style="left:{largeur:.2f}%">{v} ⟦jours|days⟧</em></span>')
    ecrire("permis.html", o + ["</div>"])


def demande():
    """Variation des demandes de soumission, janvier à octobre 2026 : Soumission Rénovation, 30 novembre 2026."""
    d = [("Isolation", "Insulation", 82), ("Gouttières", "Gutters", 44), ("Réparation de fondations", "Foundation repair", 40), ("Drains français", "French drains", 35),
         ("Toiture", "Roofing", 18), ("Toutes les demandes", "All requests", 12), ("Projets de 60 000 $ et plus", "Projects of $60,000 and up", 3), ("Patios", "Decks", -15)]
    haut, bas = max(v for *_, v in d), -min(v for *_, v in d)
    etendue = haut + bas
    zero = bas / etendue * 100
    fr = ", ".join(f"{a} {'plus' if v > 0 else 'moins'} {abs(v)} %" for a, _, v in d)
    en = ", ".join(f"{b} {'plus' if v > 0 else 'minus'} {abs(v)}%" for _, b, v in d)
    o = [f'<div class="barres" role="img" aria-label="⟦Variation des demandes de soumission au Québec, de janvier à octobre 2026 par rapport à 2025 : {fr}|Change in quote requests in Québec, January to October 2026 compared with 2025: {en}⟧">']
    for a, b, v in d:
        largeur = abs(v) / etendue * 100
        gauche = zero if v > 0 else zero - largeur
        genre = ' class="bas"' if v < 0 else (' class="ref"' if a.startswith("Toutes") else "")
        o.append(f'<b>⟦{a}|{b}⟧</b><span class="rail"><i{genre} style="left:{gauche:.2f}%;width:{largeur:.2f}%"></i>'
                 f'<em style="left:{(gauche + largeur) if v > 0 else zero:.2f}%">{"+" if v > 0 else "−"}{abs(v)}⟦ %|%⟧</em></span>')
    ecrire("demande.html", o + ["</div>"])


def prix():
    """Composition du prix de l'exemple du chapitre 9 : tout changement ici doit suivre dans le tableau du chapitre."""
    d = [("Main-d'œuvre", "Labour", 23040, "#0078d4", "#fff"), ("Matériaux", "Materials", 21460, "#4aa3e8", "#00102a"),
         ("Sous-traitants", "Subcontractors", 26300, "#93cbf8", "#00102a"), ("Conditions de chantier", "Site costs", 4200, "#c3e0fa", "#00102a"),
         ("Imprévus", "Contingency", 6000, "#fed7aa", "#00102a"), ("Frais généraux", "Overhead", 16200, "#fdba74", "#00102a"), ("Profit", "Profit", 10800, "#f97316", "#00102a")]
    total = sum(v for _, _, v, *_ in d)
    direct = sum(v for _, _, v, *_ in d[:4])
    assert (direct, total) == (75000, 108000) and d[4][2] == direct * 0.08 and d[5][2] == total * 0.15 and d[6][2] == total * 0.10
    fr = lambda v: f"{v:,} $".replace(",", " ")
    en = lambda v: f"${v:,}"
    o = [f'<div class="pile" role="img" aria-label="⟦Composition d\'un prix de {fr(total)} : ' + ", ".join(f"{a} {fr(v)}" for a, _, v, *_ in d) + f"|What a {en(total)} price is made of: " + ", ".join(f"{b} {en(v)}" for _, b, v, *_ in d) + '⟧">']
    for _, _, v, fond, encre in d:
        part = v / total * 100
        o.append(f'<i style="width:{part:.2f}%;background:{fond};color:{encre}">' + (f"⟦{part:.0f} %|{part:.0f}%⟧" if part > 8 else "") + "</i>")
    o.append('</div>\n<div class="pile-l">')
    for a, b, v, fond, _ in d:
        o.append(f'<div><i style="background:{fond}"></i><span>⟦{a}|{b}⟧</span><b>⟦{fr(v)}|{en(v)}⟧</b></div>')
    o.append(f'<div class="total"><i></i><span>⟦Prix avant taxes|Price before taxes⟧</span><b>⟦{fr(total)}|{en(total)}⟧</b></div>')
    ecrire("prix.html", o + ["</div>"])


def maison_neuve():
    """Coût direct d'une maison neuve, en % : moyenne de quatre soumissions lues le 23 décembre 2026 (chapitre 9).
    Total du corps de métier, puis ce qui va aux heures de l'équipe. Mêmes parts dans gabarit/calculs.js : tester.mjs les compare."""
    d = [("Structure et charpente", "Structure and framing", 24.972, 15.265), ("Finition intérieure", "Interior finishing", 16.434, 1.825),
         ("Finition extérieure", "Exterior finishing", 15.308, 11.625), ("Excavation et terrassement", "Excavation and site work", 11.402, 0),
         ("Fondation", "Foundation", 6.890, 0.439), ("Portes et fenêtres", "Doors and windows", 5.659, 1.340), ("Isolation", "Insulation", 5.077, 4.531),
         ("Toiture", "Roofing", 3.721, 1.592), ("Plomberie", "Plumbing", 3.441, 0), ("Électricité", "Electrical", 2.941, 0),
         ("Ventilation et chauffage", "Ventilation and heating", 2.124, 0), ("Location d'équipement", "Equipment rental", 1.247, 0),
         ("Garanties et assurances", "Guarantee and insurance", 0.780, 0)]
    total, equipe = sum(t for _, _, t, _ in d), sum(e for *_, e in d)
    assert abs(total - 100) < 0.01 and round(equipe) == 37, "les parts ne font plus 100 %, ou l'équipe n'est plus à 37 %"
    assert d == sorted(d, key=lambda x: -x[2]), "les corps de métier ne sont plus en ordre"
    fr = lambda v: f"{v:.1f} %".replace(".", ",")
    en = lambda v: f"{v:.1f}%"
    dit_fr = "; ".join(a + " " + fr(t) + (f", dont {fr(e)} pour les heures de l'équipe" if e else "") for a, _, t, e in d)
    dit_en = "; ".join(b + " " + en(t) + (f", including {en(e)} for the crew's hours" if e else "") for _, b, t, e in d)
    o = ['<div class="pile-l legende">',
         f'<div><i class="heures"></i><span>⟦Heures de l\'équipe|Crew hours⟧</span><b>⟦{equipe:.0f} %|{equipe:.0f}%⟧</b></div>',
         f'<div><i></i><span>⟦Matériaux, sous-traitants et le reste|Materials, subcontractors and the rest⟧</span><b>⟦{100 - equipe:.0f} %|{100 - equipe:.0f}%⟧</b></div>',
         '</div>',
         f'<div class="barres" role="img" aria-label="⟦Part de chaque corps de métier dans le coût direct d\'une maison neuve : {dit_fr}|Share of each trade in the direct cost of a new house: {dit_en}⟧">']
    echelle = 86 / d[0][2]
    for a, b, t, e in d:
        bulle_fr = f"{a} : {fr(t)}" + (f", dont {fr(e)} pour les heures de l'équipe" if e else "")
        bulle_en = f"{b}: {en(t)}" + (f", including {en(e)} for the crew's hours" if e else "")
        o.append(f'<b>⟦{a}|{b}⟧</b><span class="rail" title="⟦{bulle_fr}|{bulle_en}⟧">'
                 + (f'<i class="heures" style="left:0;width:{e * echelle:.2f}%"></i>' if e else "")
                 + f'<i style="left:{e * echelle:.2f}%;width:{(t - e) * echelle:.2f}%"></i><em style="left:{t * echelle:.2f}%">⟦{fr(t)}|{en(t)}⟧</em></span>')
    ecrire("maison-neuve.html", o + ["</div>"])


def echeancier():
    """Échéancier fictif d'un agrandissement, en semaines : début, fin, genre (cle, fin ou rien)."""
    duree = 15
    taches = [
        ("Fabrication des fenêtres", "Window manufacturing", 0, 5, ""),
        ("Excavation et fondations", "Excavation and foundation", 0, 3, "cle"),
        ("Charpente et toit", "Framing and roof", 3, 6, "cle"),
        ("Pose des fenêtres", "Window installation", 6, 7, "cle"),
        ("Plomberie, électricité, ventilation", "Plumbing, electrical, ventilation", 7, 9, "cle"),
        ("Revêtement extérieur", "Exterior siding", 7, 10, ""),
        ("Isolation et gypse", "Insulation and drywall", 9, 11, "cle"),
        ("Finition intérieure", "Interior finishing", 11, 14, "cle"),
        ("Réserve", "Buffer", 14, 15, "fin"),
    ]
    chemin = [t for t in taches if t[4]]
    assert chemin[0][2] == 0 and chemin[-1][3] == duree, "le chemin critique ne couvre plus toute la durée"
    assert all(a[3] == b[2] for a, b in zip(chemin, chemin[1:])), "le chemin critique a un trou"
    dit_fr = ", ".join(f"{a} semaines {d} à {f}" for a, _, d, f, _ in taches)
    dit_en = ", ".join(f"{b} weeks {d} to {f}" for _, b, d, f, _ in taches)
    o = [f'<div class="gantt" role="img" aria-label="⟦Échéancier de {duree} semaines : {dit_fr}|{duree}-week schedule: {dit_en}⟧">',
         '<div class="axe"><span>⟦Sem. 0|Wk 0⟧</span><span style="left:20%">3</span><span style="left:40%">6</span><span style="left:60%">9</span><span style="left:80%">12</span><span>15</span></div>']
    for a, b, d, f, genre in taches:
        texte = f"{f - d} ⟦sem.|wk⟧" if f - d > 1 else ""
        classe = f' class="{genre}"' if genre else ""
        o.append(f'<b>⟦{a}|{b}⟧</b><span class="rail"><i{classe} style="left:{d / duree * 100:.2f}%;width:{(f - d) / duree * 100:.2f}%">{texte}</i></span>')
    ecrire("echeancier.html", o + ["</div>"])


if __name__ == "__main__":
    salaire()
    infractions()
    permis()
    demande()
    prix()
    maison_neuve()
    echeancier()
    print("graphiques : ok")
