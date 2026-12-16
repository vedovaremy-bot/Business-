# Affiches « France Vintage » pour Etsy

| Fichier | Rôle |
|---|---|
| `01-gorges-du-verdon.png` | La première affiche (la tienne) |
| `prompts-images.md` | Les prompts des 50 lieux, dans le même style que le Verdon |
| `annonces-etsy.csv` | Pour chaque lieu : titre Etsy, 13 mots-clés, description (avec la mention IA) et alertes de droits |
| `preparer_affiche.py` | Crée les 5 fichiers d'impression et une image de présentation encadrée |
| `generer_annonces.py` | Régénère le CSV et les prompts (pour ajouter des lieux) |
| `boutique/` | Bannière, logo et tous les textes pour ouvrir la boutique Etsy (`boutique-etsy.md`) |

## Le circuit pour une affiche (environ 10 min)
1. **Créer l'image** : colle le prompt du lieu dans ton outil d'image, au format portrait 2:3. **Vérifie l'orthographe du titre.**
2. **Agrandir l'image** avec Upscayl (gratuit, upscayl.org), en x4.
3. **Préparer les fichiers** : `python3 preparer_affiche.py image.png`. Tu obtiens 5 fichiers JPG et une image de présentation dans `pret-a-vendre/`.
4. **Créer l'annonce Etsy** :
   - Catégorie : Art et objets de collection → Estampes → Impressions numériques.
   - Type : « Fichier numérique ». Envoie les 5 JPG.
   - Photos de l'annonce : l'image de présentation encadrée en premier, puis l'affiche seule.
   - Titre, mots-clés et description : copie-les depuis `annonces-etsy.csv`.
   - Section « Comment a-t-il été fabriqué ? » : indique honnêtement l'usage d'un outil d'IA.
   - **Prix conseillé : 5,90 €**, et un lot de 3 affiches au choix à 14,90 €.

## Règles à respecter
- Ne publie **pas** une affiche dont la colonne `a_verifier` est remplie avant d'avoir fait la vérification indiquée.
- **Pas de Tour Eiffel illuminée la nuit, pas de Pyramide du Louvre, pas de Versailles ni de Chambord** (droits d'auteur et domaines nationaux).
- Ne reprends jamais l'œuvre d'un autre artiste et ne mets pas « dans le style de [artiste] » dans les prompts.

## Objectif
Mets 10 affiches en ligne la première semaine, puis 40 à 50 en un mois. Ensuite, ajoute l'impression à la demande (Gelato ou Printful, connectés à Etsy) pour vendre des affiches papier entre 25 et 45 €.
