# TO DO :

## Evolutions possibles :

- rendre le code fonctionnel pour d'autres langues et permettre de choisir

- stocker les résultats dans le session state pour éviter de tout devoir relancer

- Permettre de télécharger le résultat, soit en pdf soit en excel (pour l'instant il n'y a que le CSV, mais ça n'est pas idéal pour les non-techniques)

- Permettre d'upload des documents textes

- Explorer le site Gutenberg.org et regarder s'il n'y a pas une API qui permettrait de rechercher un livre sans avoir besoin de l'URL exacte

## Spécifications de l'utilisateur (à préciser avec lui)

- Permettre de récupérer la traduction des mots automatiquement :
    - Noms : genre + pluriel
    - Verbes :
        - irrégulier ou non
        - si irrégulier : 
            - infinitif
            - 3ème pers. sing. prés. indic
            - 3e pers. sing. perfect.
            - subjonctif 2
        - si particule séparable : écrire la particule avec un "/" (ex: "an/rufen")
    - généré ou à partir d'un dictionnaire

# Modèles de SPACY :

- Français : fr_core_news_sm (ou md, lg, trf)
- Anglais : en_core_web_sm
- Espagnol : es_core_news_sm
- Italien : it_core_news_sm
- Chinois : zh_core_web_sm

La liste complète des langues prises en charge est disponible sur la documentation officielle de spaCy.
