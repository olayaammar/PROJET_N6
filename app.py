import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from calculs import calcul_etages, calcul_taux


st.set_page_config(page_title="Absorption Gas-Liquid", layout="wide")

st.title("Simulation d'une colonne d'absorption")
st.write("Méthode McCabe-Thiele")

st.sidebar.header("Paramètres")

G = st.sidebar.number_input("Débit gaz G'", value=150.0)
L = st.sidebar.number_input("Débit solvant L'", value=200.0)
y0 = st.sidebar.number_input("Fraction molaire gaz entrée y0", value=0.06)
x0 = st.sidebar.number_input("Fraction molaire liquide entrée x0", value=0.0)
m = st.sidebar.number_input("Constante d'équilibre m", value=0.5)
y_target = st.sidebar.number_input(
    "Fraction molaire gaz sortie cible",
    value=0.006,
    step=0.001,
    format="%.3f"
)

if st.sidebar.button("Calculer"):

    params = {
        "G":G,
        "L":L,
        "y0":y0,
        "x0":x0,
        "m":m,
        "y_target":y_target
    }

    X,Y,stage = calcul_etages(**params)

    taux = calcul_taux(Y)

    st.subheader("Résultats")

    st.write("Nombre d'étages théoriques :",stage)
    st.write("Taux d'absorption :",round(taux,2),"%")

    st.subheader("Tableau des compositions")

    data = {
        "Etage":list(range(len(X))),
        "X":X,
        "Y":Y
    }

    st.dataframe(data)

    st.subheader("Diagramme McCabe-Thiele")

    Xeq = np.linspace(0,max(X)*1.2,200)
    Yeq = m*Xeq

    fig,ax = plt.subplots()

    ax.plot(Xeq,Yeq,label="Equilibre")

    for i in range(len(X)-1):
        ax.plot([X[i],X[i+1]],[Y[i],Y[i]],"r")
        ax.plot([X[i+1],X[i+1]],[Y[i],Y[i+1]],"r")

    ax.scatter(X,Y)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.grid()

    st.pyplot(fig)