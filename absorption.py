import numpy as np
import matplotlib.pyplot as plt

print("===== ABSORPTION GAZ-LIQUIDE =====")

# =========================
# INPUT
# =========================

G = float(input("Débit gaz G' (mol/h) : "))
L = float(input("Débit solvant L' (mol/h) : "))
y0 = float(input("Fraction molaire gaz entrée y0 : "))
x0 = float(input("Fraction molaire solvant entrée x0 : "))
m = float(input("Constante d'équilibre m : "))
y_target = float(input("Fraction molaire gaz sortie désirée : "))

# =========================
# CONVERSION
# =========================

Y0 = y0/(1-y0)
X0 = 0

print("\nY0 =",Y0)

# =========================
# EQUILIBRE
# =========================

def equilibrium(X):
    return m*X

# =========================
# CALCUL ETAGES
# =========================

X=[X0]
Y=[Y0]

stage=0

while True:

    # calcul Xi
    Xi=(G/L)*(Y[stage])+X0

    # calcul Yi
    Yi=equilibrium(Xi)

    X.append(Xi)
    Y.append(Yi)

    stage+=1

    # condition arrêt
    y_current = Yi/(1+Yi)

    if y_current <= y_target:
        break

# =========================
# RESULTATS ANALYTIQUES
# =========================

print("\n----- RESULTATS -----")

for i in range(1,stage+1):
    print(f"Etage {i} : X{i} = {X[i]:.5f}   Y{i} = {Y[i]:.5f}")

print("\nNombre d'étages théoriques =",stage)

# =========================
# TAUX ABSORPTION
# =========================

tau=(Y0-Y[-1])/Y0*100

print("Taux d'absorption =",tau,"%")

# =========================
# GRAPHE McCabe-Thiele
# =========================

Xeq=np.linspace(0,max(X)*1.2,100)
Yeq=m*Xeq

plt.figure(figsize=(7,7))

plt.plot(Xeq,Yeq,label="Equilibre")

# marches
for i in range(stage):
    plt.plot([X[i],X[i+1]],[Y[i],Y[i]],'r')
    plt.plot([X[i+1],X[i+1]],[Y[i],Y[i+1]],'r')

plt.scatter(X,Y)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Diagramme McCabe-Thiele")
plt.grid()
plt.legend()

plt.show()