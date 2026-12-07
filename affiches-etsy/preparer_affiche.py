"""Prépare une affiche pour Etsy : 5 fichiers d'impression + 1 image de présentation encadrée.

Usage : python3 preparer_affiche.py chemin/vers/affiche.png [dossier_sortie]

Conseil : agrandis d'abord l'image avec Upscayl (gratuit, upscayl.org) en x4.
Ce script agrandit aussi, mais de façon simple : le résultat est moins net qu'avec Upscayl.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageStat

FORMATS = {  # nom : (largeur, hauteur) en pixels, ~300 dpi sur le format indiqué
    "ratio-2x3_20x30-40x60-60x90cm": (4800, 7200),
    "ratio-3x4_30x40-45x60cm": (5400, 7200),
    "ratio-4x5_40x50cm": (4800, 6000),
    "format-ISO_A4-A3-A2": (4961, 7016),
    "ratio-5x7_50x70cm": (5000, 7000),
}

def couleur_bord(im):
    w, h = im.size
    gauche = im.crop((0, 0, max(2, w // 100), h)); droite = im.crop((w - max(2, w // 100), 0, w, h))
    a, b = ImageStat.Stat(gauche).mean, ImageStat.Stat(droite).mean
    return tuple(int((x + y) / 2) for x, y in zip(a[:3], b[:3]))

def adapter(im, cible):
    """Élargit le fond avec la couleur du bord (sans rien couper au titre), puis redimensionne."""
    tw, th = cible; w, h = im.size
    r = tw / th
    if w / h < r:   # plus étroite que la cible : on ajoute des bandes sur les côtés
        nw = round(h * r); fond = Image.new("RGB", (nw, h), couleur_bord(im)); fond.paste(im, ((nw - w) // 2, 0)); im = fond
    elif w / h > r: # plus large : on ajoute en haut et en bas
        nh = round(w / r); fond = Image.new("RGB", (w, nh), couleur_bord(im)); fond.paste(im, (0, (nh - h) // 2)); im = fond
    return im.resize(cible, Image.LANCZOS)

def maquette(im, chemin):
    W, H = 2000, 2000
    fond = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(fond)
    for y in range(H):  # mur beige dégradé
        c = int(236 - 18 * y / H); d.line([(0, y), (W, y)], fill=(c, c - 6, c - 16))
    d.rectangle([0, int(H * .84), W, H], fill=(176, 140, 104))  # parquet / meuble
    ph = int(H * .62); pw = int(ph * im.width / im.height); x = (W - pw) // 2; y = int(H * .12)
    cadre = 26; passe = 60
    ombre = Image.new("L", (W, H), 0); ImageDraw.Draw(ombre).rectangle([x - cadre - passe + 18, y - cadre - passe + 28, x + pw + cadre + passe + 18, y + ph + cadre + passe + 28], fill=150)
    fond.paste((60, 50, 40), (0, 0), ombre.filter(ImageFilter.GaussianBlur(28)))
    d.rectangle([x - cadre - passe, y - cadre - passe, x + pw + cadre + passe, y + ph + cadre + passe], fill=(38, 34, 30))
    d.rectangle([x - passe, y - passe, x + pw + passe, y + ph + passe], fill=(248, 246, 240))
    fond.paste(im.resize((pw, ph), Image.LANCZOS), (x, y))
    fond.save(chemin, quality=90)

def main():
    src = sys.argv[1]; nom = os.path.splitext(os.path.basename(src))[0]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(src)), "pret-a-vendre", nom)
    os.makedirs(out, exist_ok=True)
    im = Image.open(src).convert("RGB")
    if im.width < 3000:
        print(f"⚠️  Image petite ({im.width}×{im.height}). Pour une impression nette, agrandis-la d'abord avec Upscayl (x4).")
    for fmt, taille in FORMATS.items():
        p = os.path.join(out, f"{nom}_{fmt}.jpg")
        adapter(im, taille).save(p, quality=92, dpi=(300, 300), optimize=True)
        mo = os.path.getsize(p) / 1e6
        print(f"✓ {os.path.basename(p)}  {taille[0]}×{taille[1]}  {mo:.1f} Mo" + ("  ⚠️ > 20 Mo, limite Etsy" if mo > 20 else ""))
    maquette(im, os.path.join(out, f"{nom}_presentation-cadre.jpg"))
    print("✓ image de présentation encadrée")
    print("Dossier :", out)

if __name__ == "__main__":
    main()
