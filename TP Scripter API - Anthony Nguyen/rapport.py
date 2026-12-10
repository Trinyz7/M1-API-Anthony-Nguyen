# Exercice 6 : mini-projet, rapport d'activité des utilisateurs
#
# 5 requêtes HTTP au total (une par route : users, posts, comments, todos, albums),
# tout le reste est calculé en Python.
import csv
import json
import sys

import api

# 1. Récupération des données : une requête par route
# Si une route ne répond pas, on s'arrête proprement avec un message.
donnees = {}
for route in ["users", "posts", "comments", "todos", "albums"]:
    resultat = api.appel_api("/" + route)
    if resultat is None:
        print("L'API est injoignable, le rapport n'a pas pu être généré.")
        sys.exit(1)
    donnees[route] = resultat

utilisateurs = donnees["users"]
articles = donnees["posts"]
commentaires = donnees["comments"]
taches = donnees["todos"]
albums = donnees["albums"]

# 2. Calculs pour chaque utilisateur
# On retrouve l'auteur d'un commentaire en passant par son article : postId -> userId
auteur_du_post = {}
for p in articles:
    auteur_du_post[p["id"]] = p["userId"]

lignes = []
for u in utilisateurs:
    uid = u["id"]

    nb_articles = 0
    for p in articles:
        if p["userId"] == uid:
            nb_articles += 1

    nb_commentaires = 0
    for c in commentaires:
        if auteur_du_post[c["postId"]] == uid:
            nb_commentaires += 1

    nb_taches = 0
    nb_terminees = 0
    for t in taches:
        if t["userId"] == uid:
            nb_taches += 1
            if t["completed"]:
                nb_terminees += 1
    if nb_taches > 0:
        taux = round(nb_terminees / nb_taches * 100, 1)
    else:
        taux = 0.0

    nb_albums = 0
    for a in albums:
        if a["userId"] == uid:
            nb_albums += 1

    lignes.append({
        "id": uid,
        "nom": u["name"],
        "ville": u["address"]["city"],
        "articles": nb_articles,
        "commentaires_recus": nb_commentaires,
        "taches": nb_taches,
        "taux_termine": taux,
        "albums": nb_albums,
    })

# Tri par nombre de commentaires reçus, du plus grand au plus petit
# key indique sur quelle valeur trier, reverse=True pour l'ordre décroissant
lignes.sort(key=lambda ligne: ligne["commentaires_recus"], reverse=True)

# 3. Export CSV
colonnes = ["id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"]
with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=colonnes)
    writer.writeheader()
    writer.writerows(lignes)

# 4. Export JSON
with open("rapport.json", "w", encoding="utf-8") as f:
    json.dump(lignes, f, indent=4, ensure_ascii=False)

# 5. Résumé dans le terminal
# "Le plus actif" : tout le monde a le même nombre d'articles, de commentaires, de tâches et d'albums
# sur JSONPlaceholder, donc je prends celui qui a le meilleur taux de tâches terminées.
plus_actif = lignes[0]
for ligne in lignes:
    if ligne["taux_termine"] > plus_actif["taux_termine"]:
        plus_actif = ligne

somme_taux = 0
for ligne in lignes:
    somme_taux += ligne["taux_termine"]
moyenne_taux = somme_taux / len(lignes)

print("Rapport généré : rapport.csv et rapport.json")
print(f"Utilisateur le plus actif : {plus_actif['nom']}")
print(f"Taux moyen de tâches terminées : {moyenne_taux:.1f} %")
print(f"Nombre de requêtes HTTP envoyées : {api.nb_requetes}")
