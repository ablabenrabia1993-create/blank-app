import streamlit as st
import pandas as pd

st.set_page_config(page_title="Production Animale", layout="wide")

st.title("Tableau de bord - Production Animale")
st.write("Analyse des données de production animale")

df = pd.read_csv("animaux.csv")

# Indicateurs
c1, c2, c3 = st.columns(3)

c1.metric("Nombre d'animaux", len(df))
c2.metric("Poids moyen", f"{df['Poids_kg'].mean():.1f} kg")
c3.metric("Gain moyen", f"{df['Gain_poids_kg'].mean():.1f} kg")

# Tableau
st.subheader("Donnees des animaux")
st.dataframe(df)

# Graphique 1
st.subheader("1. Consommation et gain de poids")
st.scatter_chart(
    df,
    x="Consommation_kg_j",
    y="Gain_poids_kg",
    color="Performance"
)

# Graphique 2
st.subheader("2. Poids des animaux")
st.bar_chart(
    df,
    x="Animal",
    y="Poids_kg"
)

# Graphique 3
st.subheader("3. Gain de poids par animal")
st.bar_chart(
    df,
    x="Animal",
    y="Gain_poids_kg"
)

# Analyse
st.subheader("Analyse descriptive")
st.write("Poids moyen :", round(df["Poids_kg"].mean(), 2), "kg")
st.write("Gain moyen :", round(df["Gain_poids_kg"].mean(), 2), "kg")
st.write("Consommation moyenne :", round(df["Consommation_kg_j"].mean(), 2), "kg/jour")

st.success("Analyse terminee avec succes.")
