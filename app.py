import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="TP Open Science", layout="wide")

st.title("Travail Pratique - Open Science")
st.subheader("Analyse des données appliquée à la production animale")

st.write("Bienvenue dans notre application d'analyse des données.")

st.header("1. Introduction")
st.write("""
L'Open Science permet de partager les connaissances,
les données et les résultats scientifiques.
Cette application présente une analyse simple
des données liées à la production animale.
""")

st.header("2. Tableau des données")

data = {
    "Animal": ["Vache", "Brebis", "Chèvre"],
    "Production laitière (L/jour)": [20, 2, 3]
}

df = pd.DataFrame(data)
st.dataframe(df)

st.header("3. Représentation graphique")

fig, ax = plt.subplots()
ax.bar(df["Animal"], df["Production laitière (L/jour)"])
ax.set_ylabel("Production laitière (L/jour)")
ax.set_title("Production laitière par animal")

st.pyplot(fig)

st.header("4. Conclusion")
st.write("""
L'analyse des données permet de comparer la production
animale et de faciliter l'interprétation des résultats.
""")
