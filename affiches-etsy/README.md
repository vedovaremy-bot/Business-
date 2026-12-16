# Vintage Voyage : affiches de voyage par pays pour Etsy

Une boutique, une collection par pays (environ 30 affiches chacune), toutes dans le même style que l'affiche du Verdon.

| Collection | Lieux | Dossier |
|---|---|---|
| 🇫🇷 France Vintage | 30 + 20 en réserve | `pays/france/` |
| 🇬🇧 England Vintage | 30 | `pays/angleterre/` |
| 🇮🇹 Italia Vintage | 30 | `pays/italie/` |

Dans chaque dossier de `pays/` :
- `prompts-images.md` : les prompts à coller dans ChatGPT, lieu par lieu ;
- `annonces-etsy.csv` : pour chaque lieu, le titre, les 13 mots-clés et la description **en français et en anglais**, plus une colonne `a_verifier` pour les droits.

## Fichiers
| Fichier | Rôle |
|---|---|
| `01-gorges-du-verdon.png` | L'affiche modèle : joins-la à ChatGPT à chaque création |
| `collections/*.py` | La liste des lieux de chaque pays. **Pour ajouter un pays**, copie `italie.py` et remplis-le |
| `generer_collections.py` | Regénère les prompts et les annonces : `python3 generer_collections.py` |
| `preparer_affiche.py` | Crée les 5 fichiers d'impression et l'image de présentation encadrée |
| `creer_visuels_boutique.py` | Crée la bannière et le logo de la boutique |
| `boutique/` | Bannière, logo et tous les textes pour ouvrir la boutique (`boutique-etsy.md`) |

## Le circuit pour une affiche (environ 10 min)
1. **ChatGPT** : joins l'affiche du Verdon, écris « Crée une nouvelle affiche exactement dans le même style que celle-ci », puis colle le prompt du lieu. **Vérifie l'orthographe du titre.**
2. **Upscayl** (gratuit, upscayl.org) : agrandis l'image en x4.
3. **Préparation** : `python3 preparer_affiche.py image.png` crée 5 JPG et l'image de présentation dans `pret-a-vendre/`.
4. **Etsy** : type « Fichier numérique », envoie les 5 JPG, mets l'image de présentation en première photo, copie le titre, les mots-clés et la description depuis le CSV, puis ajoute la traduction anglaise. Indique l'usage de l'IA dans « Comment a-t-il été fabriqué ? ».
   **Prix conseillé : 5,90 €**, et un lot de 3 affiches au choix à 14,90 €.

## Ordre conseillé
1. **France** : les 30 premières affiches, à raison de 10 par semaine.
2. **Italie** : la plus demandée sur Etsy après la France (Amalfi, Cinque Terre, Dolomites).
3. **Angleterre**.
4. Ensuite, selon ce qui se vend : Espagne, Grèce, Portugal, Suisse, Japon… Dis-moi le pays et je prépare sa liste.

## Droits : ce qui change selon le pays
- **France** : pas de Tour Eiffel illuminée la nuit, pas de Pyramide du Louvre, pas de Versailles ni de Chambord (droits d'auteur et domaines nationaux).
- **Italie** : la loi interdit de vendre l'image d'un bien culturel public (Colisée, Pompéi, statues, musées…) sans autorisation et redevance. La collection mise donc sur les paysages, la mer, les lacs et les villages.
- **Angleterre** : la loi est plus souple pour les bâtiments visibles depuis la rue. Stonehenge et St Michael's Mount sont signalés à vérifier.
- **Partout** : ne publie pas une affiche dont la colonne `a_verifier` est remplie avant d'avoir fait la vérification, et n'écris jamais « dans le style de [artiste] » dans un prompt.
