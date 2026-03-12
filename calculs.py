def calcul_etages(G,L,y0,x0,m,y_target):

    Y0 = y0/(1-y0)
    X0 = x0

    X=[X0]
    Y=[Y0]

    stage=0

    while True:

        Xi = (G/L)*Y[stage] + X0
        Yi = m*Xi

        X.append(Xi)
        Y.append(Yi)

        stage += 1

        y_sortie = Yi/(1+Yi)

        if y_sortie <= y_target:
            break

    return X,Y,stage


def calcul_taux(Y):

    Y0 = Y[0]
    Yf = Y[-1]

    taux = (Y0 - Yf)/Y0*100

    return taux


def afficher_tableau(X,Y):

    print("\n===== Tableau des étages =====")

    print("Etage | X | Y")

    for i in range(1,len(X)):

        print(f"{i} | {X[i]:.5f} | {Y[i]:.5f}")


def comparaison_solvant(G,y0,x0,m,y_target):

    L_values = [200,300]

    resultats=[]

    for L in L_values:

        X,Y,stage = calcul_etages(G,L,y0,x0,m,y_target)

        taux = calcul_taux(Y)

        resultats.append({
            "L":L,
            "etages":stage,
            "taux":taux
        })

    return resultats


def afficher_comparaison(resultats):

    print("\n===== Comparaison solvants =====")

    print("L | Etages | Taux")

    for r in resultats:

        print(f"{r['L']} | {r['etages']} | {r['taux']:.2f}%")