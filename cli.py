"""
pip install spacy && python -m spacy download de_core_news_sm
"""
from collections import Counter

import requests
import spacy

# nlp = spacy.load("de_core_news_sm")
# doc = nlp("Die Bäume wurden gefällt, weil der Sturm sie warf.")

# lemmes = [token.lemma_ for token in doc if token.is_alpha]
# compteur = Counter(lemmes)
# print(compteur)  # Baum: 1, werden: 1, fällen: 1, ...


# # URL du texte

print("- chargement du texte")
url = "https://www.gutenberg.org/cache/epub/22367/pg22367.txt"
reponse = requests.get(url, timeout=10)
reponse.encoding = "utf-8"  # important pour l'allemand (umlauts)
texte = reponse.text
print(f"""
NB de caractères : {len(texte)}
DEBUT : 
{texte[:50]}
FIN : 
{texte[50:]}
""")

print("- traitement : étape 1")

nlp = spacy.load("de_core_news_sm")
doc = nlp(texte)

print("- traitement : étape 2")
lemmes = [token.lemma_ for token in doc if token.is_alpha]
print(f"nb de mots : {len(lemmes)}")
print("- traitement : étape 3")
compteur = Counter(lemmes)

print("- traitement : FINI")

lines = 0
for lemma, nb in compteur.items():
    print(f"{lemma} : {nb}")
    lines += 1
    if lines > 50:
        break
