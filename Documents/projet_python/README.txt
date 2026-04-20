

Projet : Gestion d’un label musical (SahelSound Records)

Description :
Ce projet est une application console développée en Python permettant de gérer un catalogue d’artistes et d’albums.
L’utilisateur peut consulter les artistes, effectuer des recherches, ajouter de nouveaux artistes et albums, ainsi qu’analyser les données grâce à des statistiques.

Fonctionnalités :

- Consultation du catalogue (liste des artistes, recherche, détails)
- Ajout d’un artiste
- Ajout d’un album
- Analyse statistique avec Pandas (top artistes, moyenne par genre, albums par année)
- Export des données en fichier CSV

Technologies utilisées :

- Python
- JSON (stockage des données)
- Pandas (analyse des données)

Organisation du projet :

- main.py : gestion du menu et interaction avec l’utilisateur
- label.py : gestion du catalogue (ajout, recherche, modification)
- analyse.py : traitement et analyse des données avec Pandas
- catalogue.json : stockage des données
- rapport.csv : fichier généré contenant les résultats des analyses

Choix techniques :
Le format JSON a été utilisé pour stocker les données car il est simple, lisible et facilement exploitable en Python.
La bibliothèque Pandas a été utilisée pour faciliter le traitement et l’analyse des données.

Instructions d’utilisation :

1. Lancer le programme avec la commande : python main.py
2. Choisir une option dans le menu affiché
3. Suivre les instructions pour interagir avec le catalogue

Extension :
Aucune extension supplémentaire n’a été implémentée.