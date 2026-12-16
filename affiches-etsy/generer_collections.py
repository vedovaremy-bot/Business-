"""Génère, pour chaque pays de collections/, les prompts d'image et les annonces Etsy (FR + EN).

Usage :
  python3 generer_collections.py            # tous les pays
  python3 generer_collections.py italie     # un seul pays
Ajouter un pays : copier collections/italie.py, le renommer et remplir la liste LIEUX.
"""
import csv, importlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "collections"))

STYLE = ("Vintage travel poster, portrait 2:3, painterly illustrated style with vivid saturated colours, "
         "warm golden sunlight, deep blue sky, thin cream paper border. "
         "Elegant cream serif title text at the top: {texte}, small olive branch emblem above the title. "
         "Scene: {scene}. Foreground framing: {premier_plan}. "
         "High detail, no other text, no watermark, no signature.")

PETITS_MOTS = {"du", "de", "des", "la", "le", "les", "et", "à", "en", "sur",
               "di", "del", "della", "delle", "dei", "a", "d'", "of", "the", "on", "upon"}

def _cap(w): return w[:1].upper() + w[1:].lower()

def joli_titre(s):
    """« LES GORGES DU VERDON » -> « Les Gorges du Verdon », « LAGO DI COMO » -> « Lago di Como »."""
    out = []
    for i, mot in enumerate(s.split()):
        bas = mot.lower()
        if i > 0 and bas in PETITS_MOTS:
            out.append(bas); continue
        pre = ""
        if bas[:2] in ("d'", "l'") and len(bas) > 2:
            pre = bas[:2] if i > 0 else bas[0].upper() + "'"
            mot = mot[2:]
        parts = mot.split("-")
        out.append(pre + "-".join(x.lower() if j > 0 and x.lower() in PETITS_MOTS else _cap(x) for j, x in enumerate(parts)))
    return " ".join(out)

def nom_lieu(haut, titre):
    return joli_titre(f"{haut} {titre}".replace("' ", "'").strip())

def texte_affiche(haut, titre, sous):
    parts = []
    if haut: parts.append(f"small line '{haut}'")
    parts.append(f"large line '{titre}'")
    parts.append(f"then '{sous}' between two thin horizontal lines")
    return ", ".join(parts)

def tags(cands, n=13):
    out = []
    for t in cands:
        t = t.replace("'", " ").replace("  ", " ").strip().lower()
        if t and len(t) <= 20 and t not in out: out.append(t)
    return out[:n]

DESC_FR = """Affiche de voyage au style vintage : {lieu} ({region}, {pays}).

★ CE QUE VOUS RECEVEZ
Un fichier numérique haute résolution (JPG), téléchargeable immédiatement après l'achat, en 5 formats :
• 2:3 (20×30, 40×60, 60×90 cm)
• 3:4 (30×40, 45×60 cm)
• 4:5 (40×50 cm)
• Format ISO (A4, A3, A2)
• 5:7 (50×70 cm)

Aucun objet physique n'est envoyé. Le cadre n'est pas inclus.

★ COMMENT IMPRIMER
Chez vous, dans une boutique de reprographie ou chez un imprimeur en ligne. Pour un rendu optimal, choisissez un papier mat épais.

★ À SAVOIR
• Les couleurs peuvent légèrement varier selon l'écran et l'imprimante.
• Usage personnel uniquement : revente et utilisation commerciale interdites.
• Cette illustration a été créée avec l'aide d'un outil d'intelligence artificielle, puis sélectionnée, retouchée et préparée pour l'impression par nos soins.

Retrouvez toute la collection « {collection} » et nos autres pays dans la boutique."""

DESC_EN = """Vintage-style travel poster: {lieu} ({pays_en}).

★ WHAT YOU GET
One high-resolution digital file (JPG), available for instant download after purchase, in 5 sizes:
• 2:3 (4×6, 8×12, 12×18, 16×24, 20×30, 24×36 in)
• 3:4 (6×8, 9×12, 12×16, 18×24 in)
• 4:5 (8×10, 16×20 in)
• ISO (A4, A3, A2)
• 5:7 (5×7, 50×70 cm)

No physical item will be shipped. Frame not included.

★ PRINTING
Print at home, at a local print shop or with an online printing service. Thick matte paper gives the best result.

★ GOOD TO KNOW
• Colours may vary slightly depending on screens and printers.
• Personal use only: resale and commercial use are not permitted.
• This artwork was created with the help of an AI tool, then selected, retouched and prepared for print by me.

Discover the full "{collection}" collection and other countries in the shop."""

def generer(code):
    m = importlib.import_module(code)
    lieux = m.LIEUX
    if m.SERIE_1:
        ordre = {i: k for k, i in enumerate(m.SERIE_1)}
        lieux = sorted(lieux, key=lambda l: (l[0] not in ordre, ordre.get(l[0], 0)))
    rows = []
    for l in lieux:
        i, haut, titre, sous, region, scene, pp, cat, note = l
        lieu = nom_lieu(haut, titre)
        court = joli_titre(titre)
        serie = 1 if not m.SERIE_1 or i in m.SERIE_1 else 2
        rows.append({
            "num": len(rows) + 1, "serie": serie, "id": i, "lieu": lieu, "region": region, "categorie": cat,
            "prompt": STYLE.format(texte=texte_affiche(haut, titre, sous), scene=scene, premier_plan=pp),
            "titre_fr": (f"Affiche {lieu} {joli_titre(sous)} – Poster Voyage Vintage {m.PAYS} – Décoration Murale – Cadeau – Téléchargement Numérique")[:140],
            "tags_fr": ", ".join(tags([f"affiche {court}", court, f"affiche {m.PAYS}", f"poster {m.PAYS}", f"affiche {region}", region,
                                         "affiche voyage", "poster vintage", "decoration murale", "cadeau voyage", "art mural", "affiche retro", "travel poster"])),
            "description_fr": DESC_FR.format(lieu=lieu, region=region, pays=m.PAYS, collection=m.COLLECTION),
            "titre_en": (f"{lieu} {m.PAYS_EN} Travel Poster – Vintage Retro Print – Wall Art Decor – Travel Gift – Digital Download")[:140],
            "tags_en": ", ".join(tags([f"{court} poster", f"{court} print", court, f"{m.PAYS_EN} poster", f"{m.PAYS_EN} print", f"{m.PAYS_EN} wall art",
                                         "travel poster", "vintage poster", "retro travel print", "printable wall art", "digital download", "travel gift", "wall decor"])),
            "description_en": DESC_EN.format(lieu=lieu, pays_en=m.PAYS_EN, collection=m.COLLECTION),
            "a_verifier": note,
        })
    for r in rows:
        assert len(r["titre_fr"]) <= 140 and len(r["titre_en"]) <= 140
        for t in (r["tags_fr"] + ", " + r["tags_en"]).split(", "): assert len(t) <= 20, t
    dossier = os.path.join(HERE, "pays", code); os.makedirs(dossier, exist_ok=True)
    with open(os.path.join(dossier, "annonces-etsy.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    with open(os.path.join(dossier, "prompts-images.md"), "w", encoding="utf-8") as f:
        f.write(f"# {m.COLLECTION} : prompts pour ChatGPT\n\n"
                f"Joins toujours l'affiche du Verdon et commence par : « Crée une nouvelle affiche exactement dans le même style que celle-ci. » "
                f"Format **portrait 2:3**. Le texte de l'affiche est en {m.LANGUE_AFFICHE} : **vérifie l'orthographe** avant de garder l'image.\n\n")
        for r in rows:
            if m.SERIE_1 and r["serie"] == 2 and rows[r["num"] - 2]["serie"] == 1:
                f.write("---\n\n# Réserve (série 2, après les 30 premiers)\n\n")
            f.write(f"## {r['num']:02d}. {r['lieu']} ({r['region']})\n")
            if r["a_verifier"]: f.write(f"> ⚠️ {r['a_verifier']}\n\n")
            f.write(f"```\n{r['prompt']}\n```\n\n")
    print(f"{m.COLLECTION:16s} {len(rows)} lieux -> pays/{code}/")

if __name__ == "__main__":
    codes = sys.argv[1:] or sorted(f[:-3] for f in os.listdir(os.path.join(HERE, "collections")) if f.endswith(".py"))
    for c in codes: generer(c)
