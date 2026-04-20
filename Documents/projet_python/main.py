import label
import analyse

CHEMIN = "catalogue.json"


def afficher_menu():
    print("\n=== SAHELSOUND RECORDS ===")
    print("1. Consulter le catalogue")
    print("2. Ajouter un artiste")
    print("3. Ajouter un album")
    print("4. Statistiques et rapport")
    print("5. Quitter")


def menu_consultation():
    print("\n--- CONSULTATION ---")
    print("a. Lister tous les artistes")
    print("b. Rechercher un artiste")
    print("c. Détail d'un artiste")


def main():
    catalogue = label.charger_catalogue(CHEMIN)

    while True:
        afficher_menu()
        choix = input("Faites votre choix (1-5) : ").strip()

        # ===== 1. CONSULTATION =====
        if choix == "1":
            menu_consultation()
            sous_choix = input("Votre choix : ").strip().lower()

            if sous_choix == "a":
                artistes = label.lister_artistes(catalogue)
                for a in artistes:
                    print(f"- {a['nom']} ({a['genre']}) | Pays: {a['pays']} | Albums: {a['nb_albums']}")
                input("Entrée pour continuer...")

            elif sous_choix == "b":
                critere = input("Chercher par (nom/genre) : ").strip().lower()
                valeur = input("Valeur : ")

                resultats = label.rechercher_artiste(catalogue, critere, valeur)

                if resultats:
                    for r in resultats:
                        print(f"{r['nom']} - ID: {r['id']}")
                else:
                    print("Aucun artiste trouvé.")

                input("Entrée pour continuer...")

            elif sous_choix == "c":
                nom = input("Nom de l'artiste : ")
                resultats = label.rechercher_artiste(catalogue, "nom", nom)

                if resultats:
                    for album in resultats[0].get("albums", []):
                        print(album)
                else:
                    print("Artiste introuvable")

                input("Entrée pour continuer...")

        # ===== 2. AJOUT ARTISTE =====
        elif choix == "2":
            print("\n--- AJOUT ARTISTE ---")

            id_art = input("ID : ")
            nom = input("Nom : ")
            genre = input("Genre : ")
            pays = input("Pays : ")

            artiste = {
                "id": id_art,
                "nom": nom,
                "genre": genre,
                "pays": pays,
                "albums": []
            }

            if label.ajouter_artiste(catalogue, artiste):
                label.sauvegarder_catalogue(catalogue, CHEMIN)
                print("Artiste ajouté avec succès")

            input("Entrée pour continuer...")

        # ===== 3. AJOUT ALBUM =====
        elif choix == "3":
            print("\n--- AJOUT ALBUM ---")

            id_artiste = input("ID artiste : ")
            titre = input("Titre : ")

            try:
                annee = int(input("Année : "))
                streams = int(input("Streams : "))
            except ValueError:
                print("Entrée invalide")
                continue

            album = {
                "titre": titre,
                "annee": annee,
                "streams": streams
            }

            if label.ajouter_album(catalogue, id_artiste, album):
                label.sauvegarder_catalogue(catalogue, CHEMIN)
                print("Album ajouté")
            else:
                print("Artiste introuvable")

            input("Entrée pour continuer...")

        # ===== 4. STATISTIQUES =====
        elif choix == "4":
            df = analyse.charger_dataframe(CHEMIN)

            print("\n--- STATISTIQUES ---")
            print("a. Top 5 artistes")
            print("b. Moyenne par genre")
            print("c. Albums par année")
            print("d. Export CSV")

            sous_choix = input("Votre choix : ").strip().lower()

            if sous_choix == "a":
                print(analyse.top_5_artistes(df))
                input("Entrée pour continuer...")

            elif sous_choix == "b":
                print(analyse.moyenne_par_genre(df))
                input("Entrée pour continuer...")

            elif sous_choix == "c":
                print(analyse.albums_par_annee(df))
                input("Entrée pour continuer...")

            elif sous_choix == "d":
                analyse.exporter_csv(df)
                print("Rapport exporté avec succès")
                input("Entrée pour continuer...")

        # ===== 5. QUITTER =====
        elif choix == "5":
            print("Au revoir !")
            break

        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()