import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Production Animale", layout="wide")

st.title("Tableau de bord - Production Animale")
st.write("Analyse des données de production animale")

df = pd.read_csv("animaux.csv")

c1, c2, c3 = st.columns(3)
c1.metric("Nombre d'animaux", len(df))
c2.metric("Poids moyen", f"{df['Poids_kg'].mean():.1f} kg")
c3.metric("Gain moyen", f"{df['Gain_poids_kg'].mean():.1f} kg")

st.subheader("Données des animaux")
st.dataframe(df)

st.subheader("1. Consommation et gain de poids")
fig1, ax1 = plt.subplots()
for p in sorted(df["Performance"].unique()):
    d = df[df["Performance"] == p]
    ax1.scatter(d["Consommation_kg_j"], d["Gain_poids_kg"], label=f"Performance {p}")
ax1.set_xlabel("Consommation (kg/j)")
ax1.set_ylabel("Gain de poids (kg)")
ax1.legend()
st.pyplot(fig1)

st.subheader("2. Distribution du poids")
fig2, ax2 = plt.subplots()
ax2.hist(df["Poids_kg"], bins=5)
ax2.set_xlabel("Poids (kg)")
ax2.set_ylabel("Nombre d'animaux")
st.pyplot(fig2)

st.subheader("3. Gain de poids par animal")
fig3, ax3 = plt.subplots()
ax3.bar(df["Animal"], df["Gain_poids_kg"])
ax3.set_xlabel("Animal")
ax3.set_ylabel("Gain de poids (kg)")
plt.xticks(rotation=45)
st.pyplot(fig3)
