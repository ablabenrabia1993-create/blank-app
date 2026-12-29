import streamlit as st
import pandas as pd

st.set_page_config(page_title="Production Animale")

data = {
    "Animal": ["A01","A02","A03","A04","A05",
               "A06","A07","A08","A09","A10"],
    "Age_mois": [12,14,11,16,13,10,15,12,17,11],
    "Poids_kg": [320,350,290,380,330,275,365,305,400,285],
    "Consommation_kg_j": [8.2,8.8,7.5,9.1,8.0,7.1,8.9,7.8,9.4,7.3],
    "Gain_poids_kg": [42,45,31,48,39,28,44,35,50,30],
    "Performance": [1,1,0,1,1,0,1,0,1,0]
}

df = pd.DataFrame(data)

st.title("Tableau de bord - Production Animale")
st.write("Analyse des données de production animale")

c1, c2, c3 = st.columns(3)

c1.metric("Nombre d'animaux", len(df))
c2.metric("Poids moyen", "330 kg")
c3.metric("Gain moyen", "39.2 kg")

st.subheader("Données des animaux")
st.dataframe(df)

st.subheader("Relation entre consommation et gain de poids")
st.scatter_chart(
    df,
    x="Consommation_kg_j",
    y="Gain_poids_kg",
    color="Performance"
)

st.subheader("Poids des animaux")
st.bar_chart(df, x="Animal", y="Poids_kg")