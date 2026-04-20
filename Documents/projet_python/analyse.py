import pandas as pd


def charger_dataframe(chemin):
    """
    Charge le fichier JSON et le transforme en DataFrame.
    Chaque album devient une ligne.
    """
    try:
        data = pd.read_json(chemin)

        df = pd.json_normalize(
            data,
            record_path="albums",
            meta=["nom", "genre", "pays"]
        )

        return df

    except Exception as e:
        print(f"Erreur lors du chargement des données : {e}")
        return pd.DataFrame()


def top_5_artistes(df):
    """
    Retourne les 5 artistes avec le plus de streams.
    """
    if df.empty:
        return "Aucune donnée disponible"

    return df.groupby("nom")["streams"].sum().sort_values(ascending=False).head(5)


def moyenne_par_genre(df):
    """
    Calcule la moyenne des streams par genre musical.
    """
    if df.empty:
        return "Aucune donnée disponible"

    return df.groupby("genre")["streams"].mean()


def albums_par_annee(df):
    """
    Compte le nombre d'albums par année.
    """
    if df.empty:
        return "Aucune donnée disponible"

    return df.groupby("annee")["titre"].count()


def exporter_csv(df, chemin="rapport.csv"):
    """
    Exporte le DataFrame en fichier CSV.
    """
    if df.empty:
        print("Aucune donnée à exporter")
        return

    df.to_csv(chemin, index=False)