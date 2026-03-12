def lire_float(message):

    while True:

        try:
            valeur = float(input(message))
            return valeur

        except:
            print("Entrée invalide, recommencez")


def lire_donnees():

    print("\n--- Entrer les données ---")

    G = lire_float("Débit gaz G' : ")
    L = lire_float("Débit solvant L' : ")
    y0 = lire_float("Fraction molaire gaz entrée y0 : ")
    x0 = lire_float("Fraction molaire solvant entrée x0 : ")
    m = lire_float("Constante d'équilibre m : ")
    y_target = lire_float("Fraction molaire gaz sortie désirée : ")

    return {
        "G":G,
        "L":L,
        "y0":y0,
        "x0":x0,
        "m":m,
        "y_target":y_target
    }