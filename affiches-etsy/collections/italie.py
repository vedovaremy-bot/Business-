"""Collection Italia Vintage.

⚠️ En Italie, les images de biens culturels publics (Colisée, Pompéi, musées, statues…)
ne peuvent pas être vendues sans autorisation et redevance (Code des biens culturels, art. 107-108).
Cette collection mise donc surtout sur les paysages, la mer, les lacs et les villages.
"""
PAYS = "Italie"
PAYS_EN = "Italy"
COLLECTION = "Italia Vintage"
LANGUE_AFFICHE = "italien"
SERIE_1 = None

# (id, ligne haute, titre, sous-titre, région, scène (anglais, pour l'IA), premier plan, catégorie, à vérifier)
LIEUX = [
 ("positano","COSTIERA AMALFITANA","POSITANO","ITALIA","Campanie","pastel houses cascading down the cliff to the beach, striped umbrellas, turquoise sea","lemon tree branch","village",""),
 ("amalfi","LA COSTIERA","AMALFI","ITALIA","Campanie","colourful harbour town between steep cliffs, small boats","bougainvillea","village",""),
 ("atrani","","ATRANI","COSTIERA AMALFITANA","Campanie","tiny white village squeezed in a gorge above a little beach","lemons and leaves","village",""),
 ("capri","ISOLA DI","CAPRI","ITALIA","Campanie","huge limestone sea stacks in a deep blue sea, white motorboats","pine branch and bougainvillea","nature",""),
 ("procida","ISOLA DI","PROCIDA","ITALIA","Campanie","harbour with pastel pink, yellow and blue fishermen's houses","fishing nets and flowers","village",""),
 ("napoli-vesuvio","GOLFO DI","NAPOLI","VESUVIO","Campanie","bay of Naples seen from a terrace with the Vesuvius volcano behind","umbrella pine branch","nature",""),
 ("manarola","CINQUE TERRE","MANAROLA","LIGURIA","Ligurie","colourful tower houses on a rocky cliff above the sea at sunset","vine leaves","village",""),
 ("vernazza","CINQUE TERRE","VERNAZZA","LIGURIA","Ligurie","small harbour with colourful houses, bell tower and boats","agave plant","village",""),
 ("portofino","","PORTOFINO","LIGURIA","Ligurie","horseshoe harbour with tall painted houses and yachts","olive branch","village",""),
 ("portovenere","","PORTOVENERE","LIGURIA","Ligurie","colourful seafront houses and a small church on the rocks","rosemary bush","village",""),
 ("bellagio","LAGO DI COMO","BELLAGIO","LOMBARDIA","Lombardie","lakeside village with ochre houses, wooden boats and mountains","wisteria","village",""),
 ("varenna","LAGO DI COMO","VARENNA","LOMBARDIA","Lombardie","pastel houses on the water, lakeside promenade, mountains","oleander flowers","village",""),
 ("lago-di-garda","","LAGO DI GARDA","ITALIA","Vénétie","wide blue lake with olive groves and mountains, small sailboats","olive tree","nature",""),
 ("tre-cime","DOLOMITI","TRE CIME","ALTO ADIGE","Dolomites","three giant rock peaks above green alpine meadows","edelweiss and larch","montagne",""),
 ("seceda","DOLOMITI","SECEDA","VAL GARDENA","Dolomites","dramatic sharp ridge of green meadows and grey peaks, wooden hut","alpine flowers","montagne",""),
 ("val-di-funes","DOLOMITI","VAL DI FUNES","ALTO ADIGE","Dolomites","small white church in green meadows below jagged peaks","larch branch","montagne",""),
 ("lago-di-braies","LAGO DI","BRAIES","DOLOMITI","Dolomites","emerald lake with wooden rowing boats and boathouse below cliffs","pine branch","montagne",""),
 ("val-d-orcia","TOSCANA","VAL D'ORCIA","ITALIA","Toscane","rolling golden hills, winding road lined with cypress trees, farmhouse","poppies","nature",""),
 ("toscana-cipressi","","TOSCANA","ITALIA","Toscane","farmhouse on a hill with cypress alley and vineyards at sunset","vine leaves and grapes","nature",""),
 ("montepulciano","TOSCANA","MONTEPULCIANO","ITALIA","Toscane","hilltop town above vineyards in warm light","grapes","village",""),
 ("burano","VENEZIA","BURANO","ITALIA","Vénétie","canal lined with brightly painted houses and small boats","laundry lines and geraniums","village",""),
 ("taormina","SICILIA","TAORMINA","ITALIA","Sicile","coastline view from a hillside town with Mount Etna smoking behind","bougainvillea","nature",""),
 ("cefalu","SICILIA","CEFALÙ","ITALIA","Sicile","old town on the beach below a huge rock, fishing boats","prickly pear cactus","village",""),
 ("scala-dei-turchi","SICILIA","SCALA DEI TURCHI","ITALIA","Sicile","white marl cliff steps above a turquoise sea","agave","nature",""),
 ("cala-goloritze","SARDEGNA","CALA GOLORITZÉ","ITALIA","Sardaigne","limestone pinnacle above a white pebble cove and crystal water","juniper branch","nature",""),
 ("costa-smeralda","SARDEGNA","COSTA SMERALDA","ITALIA","Sardaigne","granite rocks, emerald water, white sailboats","myrtle and wild flowers","nature",""),
 ("alberobello","PUGLIA","ALBEROBELLO","ITALIA","Pouilles","white trulli houses with conical stone roofs","olive branch","village",""),
 ("polignano","PUGLIA","POLIGNANO A MARE","ITALIA","Pouilles","white town on top of sea cliffs above a small cove","agave","village",""),
 ("civita","","CIVITA DI BAGNOREGIO","LAZIO","Latium","medieval village on an eroded hilltop reached by a long footbridge","olive branch","village",""),
 ("venezia","","VENEZIA","ITALIA","Vénétie","Grand Canal with gondolas and old palaces in soft light, no famous landmark in focus","mooring poles and lantern","village","Vue générale de la ville uniquement : ne pas centrer un monument public (Saint-Marc, palais des Doges)"),
]
