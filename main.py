from menu import afficher_menu
from validation import lire_donnees
from calculs import calcul_etages, calcul_taux, afficher_tableau
from calculs import comparaison_solvant, afficher_comparaison
from graphes import tracer_mccabe, graphe_comparaison
from export import exporter_csv, generer_rapport


def main():

    # variables globales du programme
    X = []
    Y = []
    stage = 0
    params = None

    print("\n===== PROGRAMME ABSORPTION GAZ-LIQUIDE =====")

    while True:

        choix = afficher_menu()

        # ---------------------------
        # 1 - Calcul des étages
        # ---------------------------
        if choix == "1":

            params = lire_donnees()

            X, Y, stage = calcul_etages(**params)

            print("\nCalcul terminé avec succès")
            print(f"Nombre d'étages théoriques = {stage}")

        # ---------------------------
        # 2 - Afficher résultats
        # ---------------------------
        elif choix == "2":

            if not X:
                print("\nVeuillez d'abord résoudre un exercice (option 1)")
            else:

                afficher_tableau(X, Y)

                taux = calcul_taux(Y)

                print(f"\nTaux d'absorption = {taux:.2f} %")

        # ---------------------------
        # 3 - Graphe McCabe-Thiele
        # ---------------------------
        elif choix == "3":

            if not X:
                print("\nVeuillez d'abord résoudre un exercice (option 1)")
            else:

                tracer_mccabe(X, Y, params["m"])

        # ---------------------------
        # 4 - Comparaison solvants
        # ---------------------------
        elif choix == "4":

            params = lire_donnees()

            resultats = comparaison_solvant(
                params["G"],
                params["y0"],
                params["x0"],
                params["m"],
                params["y_target"]
            )

            afficher_comparaison(resultats)

            graphe_comparaison(resultats)

        # ---------------------------
        # 5 - Export résultats
        # ---------------------------
        elif choix == "5":

            if not X:
                print("\nVeuillez d'abord résoudre un exercice (option 1)")
            else:

                taux = calcul_taux(Y)

                exporter_csv(X, Y)

                generer_rapport(params, stage, taux)

        # ---------------------------
        # 6 - Quitter
        # ---------------------------
        elif choix == "6":

            print("\nMerci d'avoir utilisé le programme")
            print("Fin du programme.")

            break

        else:

            print("\nChoix invalide, veuillez réessayer.")


# lancement du programme
if __name__ == "__main__":
    main()