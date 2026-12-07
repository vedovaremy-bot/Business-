"""Génère la liste des lieux, les prompts d'image et les annonces Etsy (CSV + Markdown)."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))

# (id, titre haut, titre principal, sous-titre, région, scène (anglais, pour l'IA), premier plan, catégorie, à vérifier)
LIEUX = [
 ("gorges-du-verdon","LES GORGES DU","VERDON","PROVENCE","Provence","turquoise river winding between tall white limestone cliffs","twisted pine branch and purple lavender","nature",""),
 ("calanques","LES CALANQUES DE","MARSEILLE","PROVENCE","Provence","narrow turquoise inlet between white limestone cliffs, small sailboat","Aleppo pine branch","nature",""),
 ("etretat","LES FALAISES D'","ÉTRETAT","NORMANDIE","Normandie","white chalk cliffs with the natural arch and needle rock, emerald sea, pebble beach","wild grasses on the clifftop","nature",""),
 ("chamonix","CHAMONIX","MONT-BLANC","HAUTE-SAVOIE","Alpes","snowy Mont Blanc massif above alpine village with wooden chalets","larch tree and alpine flowers","montagne",""),
 ("lac-annecy","LE LAC D'","ANNECY","HAUTE-SAVOIE","Alpes","crystal clear turquoise lake surrounded by mountains, wooden rowing boat","weeping willow branch","nature",""),
 ("dune-du-pilat","LA DUNE DU","PILAT","GIRONDE","Nouvelle-Aquitaine","giant golden sand dune between pine forest and the Atlantic ocean","maritime pine branch","nature",""),
 ("valensole","LES LAVANDES DE","VALENSOLE","PROVENCE","Provence","endless rows of purple lavender fields, lone stone farmhouse, sunset","sunflowers","nature",""),
 ("gavarnie","LE CIRQUE DE","GAVARNIE","PYRÉNÉES","Occitanie","huge glacial amphitheatre with tall waterfall, green pastures","wild rhododendrons","montagne",""),
 ("gorges-du-tarn","LES GORGES DU","TARN","LOZÈRE","Occitanie","emerald river in a deep canyon, old stone village on the bank","chestnut tree branch","nature",""),
 ("pont-d-arc","LE PONT D'","ARC","ARDÈCHE","Auvergne-Rhône-Alpes","giant natural stone arch over a green river, canoes","holm oak branch","nature",""),
 ("bavella","LES AIGUILLES DE","BAVELLA","CORSE","Corse","jagged pink granite peaks above a pine forest","Laricio pine branch","montagne",""),
 ("piana","LES CALANCHE DE","PIANA","CORSE","Corse","red granite rock formations plunging into a deep blue gulf","wild maquis flowers","nature",""),
 ("bonifacio","","BONIFACIO","CORSE","Corse","white limestone cliffs topped by an old citadel town, turquoise sea","agave plant","village",""),
 ("belle-ile","","BELLE-ÎLE-EN-MER","BRETAGNE","Bretagne","needle rocks in a wild ocean, sunlit cliffs","yellow gorse flowers","nature",""),
 ("ploumanach","CÔTE DE GRANIT ROSE","PLOUMANAC'H","BRETAGNE","Bretagne","giant pink granite boulders, small lighthouse, calm sea","heather flowers","nature",""),
 ("pointe-du-raz","LA POINTE DU","RAZ","FINISTÈRE","Bretagne","dramatic headland with lighthouse in the sea and crashing waves","wild grasses","nature",""),
 ("baie-de-somme","LA BAIE DE","SOMME","PICARDIE","Hauts-de-France","wide bay at low tide with seals on sandbanks, soft light","sea lavender","nature",""),
 ("chaine-des-puys","LA CHAÎNE DES","PUYS","AUVERGNE","Auvergne-Rhône-Alpes","row of green volcanic domes and craters, morning mist","broom flowers","nature",""),
 ("mont-ventoux","LE MONT","VENTOUX","PROVENCE","Provence","bare white summit with weather tower, cyclists on the winding road","lavender and vineyards","montagne",""),
 ("serre-poncon","LE LAC DE","SERRE-PONÇON","HAUTES-ALPES","Provence-Alpes-Côte d'Azur","turquoise mountain lake with a small chapel on an islet","larch branch","nature",""),
 ("lac-de-gaube","LE LAC DE","GAUBE","PYRÉNÉES","Occitanie","dark blue mountain lake below the Vignemale glacier","pine branch","montagne",""),
 ("ile-de-re","L'ÎLE DE","RÉ","CHARENTE-MARITIME","Nouvelle-Aquitaine","white houses with green shutters, hollyhocks, lighthouse, bicycles","pink hollyhocks","village",""),
 ("cap-ferret","LE CAP","FERRET","BASSIN D'ARCACHON","Nouvelle-Aquitaine","wooden oyster huts on stilts, colourful pinasse boats, calm lagoon","pine branch","village",""),
 ("biarritz","","BIARRITZ","PAYS BASQUE","Nouvelle-Aquitaine","rocky coast with footbridge to a rock, surfers on big waves","hydrangeas","village",""),
 ("espelette","","ESPELETTE","PAYS BASQUE","Nouvelle-Aquitaine","white Basque houses with red shutters and hanging red peppers","red peppers garland","village",""),
 ("saint-emilion","","SAINT-ÉMILION","BORDEAUX","Nouvelle-Aquitaine","medieval village with bell tower above golden vineyards in autumn","grape vine leaves","village",""),
 ("riquewihr","ROUTE DES VINS","RIQUEWIHR","ALSACE","Grand Est","colourful half-timbered houses, flower boxes, vineyards behind","geraniums","village",""),
 ("colmar","LA PETITE VENISE","COLMAR","ALSACE","Grand Est","pastel half-timbered houses along a canal with a flat boat","flower boxes","village",""),
 ("annecy-vieille-ville","LA VIEILLE VILLE","ANNECY","HAUTE-SAVOIE","Alpes","canals with flowers and the old stone island prison","geraniums","village",""),
 ("cassis","","CASSIS","PROVENCE","Provence","small colourful port with fishing boats under the Cap Canaille cliff","bougainvillea","village",""),
 ("gordes","","GORDES","LUBERON","Provence","stone hilltop village cascading down the hill at golden hour","olive tree and lavender","village",""),
 ("roussillon","","ROUSSILLON","LUBERON","Provence","ochre red and orange village and cliffs, pine trees","pine branch","village",""),
 ("eze","","ÈZE","CÔTE D'AZUR","Provence-Alpes-Côte d'Azur","medieval perched village above the Mediterranean","cactus and agave","village",""),
 ("menton","","MENTON","CÔTE D'AZUR","Provence-Alpes-Côte d'Azur","pastel coloured old town and baroque church tower above the sea","lemon tree branch","village",""),
 ("saint-tropez","","SAINT-TROPEZ","CÔTE D'AZUR","Provence-Alpes-Côte d'Azur","old harbour with pastel facades and small wooden boats","bougainvillea","village",""),
 ("collioure","","COLLIOURE","CÔTE VERMEILLE","Occitanie","colourful port with church bell tower on the sea, Catalan boats","mimosa","village",""),
 ("rocamadour","","ROCAMADOUR","LOT","Occitanie","village and sanctuaries clinging to a vertical cliff","oak branch","village",""),
 ("saint-cirq-lapopie","","SAINT-CIRQ-LAPOPIE","LOT","Occitanie","medieval village with brown roofs on a cliff above the river","walnut tree branch","village",""),
 ("conques","","CONQUES","AVEYRON","Occitanie","medieval village with slate roofs around a Romanesque abbey church","chestnut leaves","village",""),
 ("honfleur","","HONFLEUR","NORMANDIE","Normandie","old harbour with tall narrow slate-covered houses and sailboats","hydrangeas","village",""),
 ("saint-malo","","SAINT-MALO","BRETAGNE","Bretagne","granite ramparts and walled city at high tide, tall ships","sea pinks","village",""),
 ("dinan","","DINAN","BRETAGNE","Bretagne","medieval half-timbered street and old port on the river","climbing roses","village",""),
 ("pont-du-gard","LE","PONT DU GARD","OCCITANIE","Occitanie","ancient Roman three-tier aqueduct over a green river","olive branch","monument",""),
 ("nimes","LES ARÈNES DE","NÎMES","OCCITANIE","Occitanie","ancient Roman amphitheatre in warm sunlight","palm tree and oleander","monument",""),
 ("carcassonne","LA CITÉ DE","CARCASSONNE","OCCITANIE","Occitanie","medieval fortified city with double walls and pointed towers","vineyards and cypress","monument","Vérifier le règlement d'usage commercial des images auprès du Centre des monuments nationaux"),
 ("mont-saint-michel","LE","MONT-SAINT-MICHEL","NORMANDIE","Normandie","abbey on a rocky island surrounded by the bay at sunset","salt meadow sheep","monument","Vérifier le règlement d'usage commercial des images auprès du Centre des monuments nationaux"),
 ("montmartre","PARIS","MONTMARTRE","SACRÉ-CŒUR","Île-de-France","white basilica on the hill above Paris rooftops and stairs","chestnut tree blossoms","monument",""),
 ("tour-eiffel-jour","PARIS","LA TOUR EIFFEL","DE JOUR","Île-de-France","Eiffel Tower in DAYLIGHT seen from the Trocadéro gardens, blue sky","chestnut tree branch","monument","Uniquement de jour : l'éclairage nocturne est protégé par le droit d'auteur"),
 ("chenonceau","LE CHÂTEAU DE","CHENONCEAU","VAL DE LOIRE","Centre-Val de Loire","Renaissance château built on arches across the river, formal gardens","climbing roses","monument","Château privé : vérifier ses conditions d'usage commercial de l'image avant de vendre"),
 ("baie-mont-saint-michel","LA BAIE DU","MONT-SAINT-MICHEL","À MARÉE BASSE","Normandie","vast tidal bay at low tide, walkers crossing the sand, island silhouette far away","salt meadow grasses","nature","Vérifier le règlement d'usage commercial des images auprès du Centre des monuments nationaux"),
]

STYLE = ("Vintage travel poster, portrait 2:3, painterly illustrated style with vivid saturated colours, "
         "warm golden sunlight, deep blue sky, thin cream paper border. "
         "Elegant cream serif title text at the top: small line '{haut}', large line '{titre}', "
         "then '{sous}' between two thin horizontal lines, small olive branch emblem above the title. "
         "Scene: {scene}. Foreground framing: {premier_plan}. High detail, no other text, no watermark, no signature.")


def _cap(w): return w[:1].upper() + w[1:].lower()
def fr_title(s):
    """Majuscules à la française : « Les Gorges du Verdon », « Ploumanac'h », « L'Île de Ré »."""
    small = {"du", "de", "des", "la", "le", "les", "et", "à", "en", "sur"}
    out = []
    for i, word in enumerate(s.split()):
        low = word.lower()
        if i > 0 and low in small:
            out.append(low); continue
        pre = ""
        if low[:2] in ("d'", "l'") and len(low) > 2:
            pre = low[:2] if i > 0 else low[0].upper() + "'"
            word = word[2:]
        parts = word.split("-")
        out.append(pre + "-".join(x.lower() if j > 0 and x.lower() in small else _cap(x) for j, x in enumerate(parts)))
    return " ".join(out)

def nom_lieu(haut, titre):
    return fr_title(f"{haut} {titre}".replace("' ", "'").strip())

BASE_TAGS = ["affiche voyage","poster vintage","decoration murale","affiche france","cadeau voyage","art mural","travel poster","affiche retro"]

def tags_for(l):
    _, haut, titre, sous, region, *_ = l
    nom = fr_title(titre)
    cand = [f"affiche {nom}".lower(), nom.lower(), f"poster {region}".lower(), f"affiche {region}".lower(), region.lower()] + BASE_TAGS
    out = []
    for t in cand:
        t = t.replace("'", " ").strip()
        if len(t) <= 20 and t not in out: out.append(t)
    return out[:13]

def titre_etsy(l):
    _, haut, titre, sous, region, *_ = l
    lieu = nom_lieu(haut, titre)
    t = f"Affiche {lieu} {fr_title(sous)} – Poster Voyage Vintage France – Décoration Murale – Cadeau – Téléchargement Numérique"
    return t[:140]

DESC = """Affiche de voyage au style vintage : {lieu} ({region}).

★ CE QUE VOUS RECEVEZ
Un fichier numérique haute résolution (JPG), téléchargeable immédiatement après l'achat, en 5 formats :
• 2:3 (20×30, 40×60, 60×90 cm)
• 3:4 (30×40, 45×60 cm)
• 4:5 (40×50 cm)
• Format ISO (A4, A3, A2, A1)
• 5:7 (50×70 cm)

Aucun objet physique n'est envoyé. Le cadre n'est pas inclus.

★ COMMENT IMPRIMER
Chez vous, dans une boutique de reprographie ou chez un imprimeur en ligne. Pour un rendu optimal, choisissez un papier mat épais.

★ À SAVOIR
• Les couleurs peuvent légèrement varier selon l'écran et l'imprimante.
• Usage personnel uniquement : revente et utilisation commerciale interdites.
• Cette illustration a été créée avec l'aide d'un outil d'intelligence artificielle, puis sélectionnée, retouchée et préparée pour l'impression par nos soins.

Retrouvez toute la collection « France Vintage » dans la boutique."""

def main():
    rows = []
    for l in LIEUX:
        i, haut, titre, sous, region, scene, pp, cat, note = l
        lieu = nom_lieu(haut, titre)
        rows.append({"num": len(rows)+1, "id": i, "lieu": lieu, "region": region, "categorie": cat,
            "prompt": STYLE.format(haut=haut or titre, titre=titre, sous=sous, scene=scene, premier_plan=pp).replace("small line '"+titre+"', large line", "large line") if not haut else STYLE.format(haut=haut, titre=titre, sous=sous, scene=scene, premier_plan=pp),
            "titre_etsy": titre_etsy(l), "tags": ", ".join(tags_for(l)), "description": DESC.format(lieu=lieu, region=region),
            "a_verifier": note})
    with open(os.path.join(HERE, "annonces-etsy.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    with open(os.path.join(HERE, "prompts-images.md"), "w", encoding="utf-8") as f:
        f.write("# Prompts pour générer les affiches\n\nColle chaque prompt dans ton outil d'image, au format **portrait 2:3**. "
                "Vérifie que le texte est **parfaitement écrit** avant de garder une image : l'IA fait souvent des fautes.\n\n")
        for r in rows:
            f.write(f"## {r['num']:02d}. {r['lieu']} ({r['region']})\n")
            if r["a_verifier"]: f.write(f"> ⚠️ {r['a_verifier']}\n\n")
            f.write(f"```\n{r['prompt']}\n```\n\n")
    for r in rows:
        assert len(r["titre_etsy"]) <= 140
        for t in r["tags"].split(", "): assert len(t) <= 20, t
    print(len(rows), "lieux générés")

if __name__ == "__main__":
    main()
