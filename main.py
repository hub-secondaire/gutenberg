"""
uv run streamlit run main.py
"""

from collections import Counter

import pandas as pd
import requests
import streamlit as st
from langdetect import LangDetectException, detect
from spacy import load


@st.cache_resource
def load_model(name: str):
    return load(name, disable=["parser", "ner"])

def detect_lang(text: str):
    try:
        return detect(text)
    except LangDetectException:
        return ""

@st.fragment
def balloons_section():
  if st.button("Afficher les ballons à nouveau"):
    st.balloons()

st.markdown("## Extraction des mots les plus courants")
st.markdown("---")

url = st.text_input(label="Lien du texte à télécharger", value="https://www.gutenberg.org/cache/epub/22367/pg22367.txt")
if st.button(label="**Lancer l'analyse**", width="stretch"):
    st.session_state.balloons_initiaux = False
    with st.spinner("chargement du texte"):
        reponse = requests.get(url, timeout=10)
        reponse.encoding = "utf-8"  # important pour l'allemand (umlauts)
        text = reponse.text
        st.text_area(label="**Début :**", value=text[:500], disabled=True)
        st.text_area(label="**Début :**", value=text[-500:], disabled=True)
        st.markdown(f"**Nombre de caractères :** {len(text)}")
    with st.spinner("**Traitement : Elimination des phrases qui ne sont pas dans la bonne langue...**"):
        phrases_de = [
            p for p in text.split("\n")
            if p.strip() and detect_lang(p) == "de"
        ]
        text = " ".join(phrases_de)

    with st.spinner("**Chargement du dictionnaire allemand**"):
        try:
            nlp = load_model("de_core_news_sm")
        except OSError:
            from spacy.cli.download import download
            download("de_core_news_sm")
            nlp = load_model("de_core_news_sm")

    with st.spinner("**Traitement : Calcul de l'occurrence des lemmes...**"):
        doc = nlp(text)

        lemmes = [
            token.lemma_ for token in doc 
            if token.is_alpha
            # and word_frequency(token.lemma_.lower(), "de") > 0
        ]
        compteur = Counter(lemmes)
        df = pd.DataFrame(compteur.items(), columns = ["Lemme", "Occurrences"])
        df = df.sort_values(by=["Occurrences"], ascending=False, ignore_index=True)

    st.markdown(f"**Nombre de mots :** {len(lemmes)}")
    st.success("Traitement terminé avec succès !")

    st.markdown("### Résultats")    
    st.dataframe(df, height=400)
    if not st.session_state.get("balloons_initiaux"):
        st.session_state.balloons_initiaux = True
        st.balloons()
    st.balloons()
    # balloons_section()

