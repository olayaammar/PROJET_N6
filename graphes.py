import matplotlib.pyplot as plt
import numpy as np

def tracer_mccabe(X,Y,m):

    Xeq = np.linspace(0,max(X)*1.2,200)
    Yeq = m*Xeq

    plt.figure(figsize=(7,7))

    plt.plot(Xeq,Yeq,label="Courbe d'équilibre")

    for i in range(len(X)-1):

        plt.plot([X[i],X[i+1]],[Y[i],Y[i]],"r")
        plt.plot([X[i+1],X[i+1]],[Y[i],Y[i+1]],"r")

    plt.scatter(X,Y)

    plt.xlabel("X (rapport molaire liquide)")
    plt.ylabel("Y (rapport molaire gaz)")

    plt.title("Diagramme McCabe-Thiele")

    plt.grid()
    plt.legend()

    plt.savefig("resultats/graphes/mccabe.png",dpi=300)

    plt.show()


def graphe_comparaison(resultats):

    L=[r["L"] for r in resultats]
    etages=[r["etages"] for r in resultats]

    plt.figure()

    plt.plot(L,etages,marker="o")

    plt.xlabel("Débit solvant L")
    plt.ylabel("Nombre d'étages")

    plt.title("Influence du débit solvant")

    plt.grid()

    plt.savefig("resultats/graphes/comparaison.png",dpi=300)

    plt.show()