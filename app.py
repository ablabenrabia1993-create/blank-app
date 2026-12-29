import streamlit as st
import pandas as pd
import seaborn as sns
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

st.subheader("Relation entre consommation et gain de poids")
fig1, ax1 = plt.subplots()
sns.scatterplot(data=df, x="Consommation_kg_j",
                y="Gain_poids_kg", hue="Performance", ax=ax1)
st.pyplot(fig1)

st.subheader("Distribution du poids")
fig2, ax2 = plt.subplots()
sns.histplot(data=df, x="Poids_kg", bins=5, kde=True, ax=ax2)
st.pyplot(fig2)

st.subheader("Gain de poids par animal")
fig3, ax3 = plt.subplots()
sns.barplot(data=df, x="Animal", y="Gain_poids_kg", ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)
