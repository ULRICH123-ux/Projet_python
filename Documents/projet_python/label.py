import json


def charger_catalogue(chemin="catalogue.json"):
    """
    Charge et retourne les données depuis le fichier JSON.
    Si le fichier est absent ou corrompu, retourne une liste vide.
    """
    try:
        with open(chemin, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def sauvegarder_catalogue(catalogue, chemin="catalogue.json"):
    """
    Écrit les données du catalogue dans le fichier JSON.
    """
    try:
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(catalogue, f, indent=4, ensure_ascii=False)
            return True
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")
        return False


def lister_artistes(catalogue):
    """
    Retourne une liste simplifiée des artistes (nom, genre, pays, nombre d'albums).
    """
    liste_resume = []
    for artiste in catalogue:
        infos = {
            "nom": artiste["nom"],
            "genre": artiste["genre"],
            "pays": artiste["pays"],
            "nb_albums": len(artiste.get("albums", []))
        }
        liste_resume.append(infos)
    return liste_resume


def rechercher_artiste(catalogue, critere, valeur):
    """
    Recherche un artiste par nom ou par genre.
    Retourne une liste des artistes correspondants.
    """
    resultats = []
    for artiste in catalogue:
        if critere in artiste and valeur.lower() in artiste[critere].lower():
            resultats.append(artiste)
    return resultats


def ajouter_artiste(catalogue, artiste):
    """
    Ajoute un nouvel artiste après vérification de l'unicité de l'identifiant.
    """
    for a in catalogue:
        if a["id"] == artiste["id"]:
            print(f"Erreur : L'identifiant {artiste['id']} existe déjà.")
            return False

    catalogue.append(artiste)
    return True


def ajouter_album(catalogue, id_artiste, album):
    """
    Ajoute un album à un artiste existant.
    """
    for artiste in catalogue:
        if artiste["id"] == id_artiste:
            artiste.setdefault("albums", []).append(album)
            return True

    print("Erreur : artiste introuvable.")
    return False