import csv

def exporter_csv(X,Y):

    with open("resultats/fichiers/resultats.csv","w",newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Etage","X","Y"])

        for i in range(1,len(X)):

            writer.writerow([i,X[i],Y[i]])

    print("CSV sauvegardé")


def generer_rapport(params,stage,taux):

    with open("resultats/fichiers/rapport.txt","w") as f:

        f.write("===== RAPPORT ABSORPTION =====\n\n")

        for k,v in params.items():

            f.write(f"{k} : {v}\n")

        f.write(f"\nNombre d'étages : {stage}\n")

        f.write(f"Taux absorption : {taux}%\n")

    print("Rapport généré")