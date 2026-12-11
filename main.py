"""
uv run streamlit run main.py
"""

from collections import Counter
from io import BytesIO

import pandas as pd
import requests
import streamlit as st
from langdetect import LangDetectException, detect
from pandas import DataFrame
from spacy import load


@st.cache_resource
def load_model(name: str):
    return load(name, disable=["parser", "ner"])


def detect_lang(text: str):
    try:
        return detect(text)
    except LangDetectException:
        return ""

@st.cache_data
def convert_excel(df: pd.DataFrame) -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Vocabulaire")
        sheet = writer.sheets["Vocabulaire"]
        sheet.column_dimensions["A"].width = 25
        sheet.column_dimensions["B"].width = 15
    return buffer.getvalue()


############### PAGE ###############

@st.fragment
def balloons_section():
  st.markdown("---")
  if st.button("**Je veux revoir les ballons !**", width="stretch"):
    st.balloons()

sst = st.session_state

st.markdown("## Extraction des mots les plus courants")
st.markdown("---")

url = st.text_input(label="Lien du texte à télécharger", value="https://www.gutenberg.org/cache/epub/22367/pg22367.txt")
if st.button(label="**Lancer l'analyse**", width="stretch"):
    sst.balloons_initiaux = False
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
        df = pd.DataFrame(compteur.items(), columns = ["Lemme", "Occurrences"]) \
            .sort_values(by=["Occurrences"], ascending=False, ignore_index=True)

    sst.results_df = df

if "results_df" in sst:
    df: DataFrame = sst.results_df
    # st.markdown(f"**Nombre de mots :** {len(lemmes)}")
    st.markdown(f"**Nombre de mots :** {len(df)}")
    st.success("Traitement terminé avec succès !")

    st.markdown("### Résultats")
    st.dataframe(df, height=400)
    st.download_button(
        label="**Télécharger (format Excel)**",
        data=convert_excel(df),
        file_name="vocabulaire_allemand.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    if not sst.get("balloons_initiaux"):
        sst.balloons_initiaux = True
        st.balloons()
    st.balloons()
    balloons_section()

