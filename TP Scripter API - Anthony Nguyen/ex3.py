# Exercice 3 : combiner plusieurs ressources
#
# Version optimisée : chaque route est appelée une seule fois au début du script
# (/users, /posts, /comments), puis on fait les "jointures" en Python.
# -> le script envoie 3 requêtes HTTP au total.
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

utilisateurs = requests.get(f"{BASE_URL}/users").json()
articles = requests.get(f"{BASE_URL}/posts").json()
commentaires = requests.get(f"{BASE_URL}/comments").json()

# Petits dictionnaires pour retrouver facilement un élément par son id
users_par_id = {}
for u in utilisateurs:
    users_par_id[u["id"]] = u

posts_par_id = {}
for p in articles:
    posts_par_id[p["id"]] = p

# Nombre de commentaires par article (postId -> nombre)
nb_comm_par_post = {}
for c in commentaires:
    nb_comm_par_post[c["postId"]] = nb_comm_par_post.get(c["postId"], 0) + 1


# Question 1 : titre, auteur et nombre de commentaires d'un article
def afficher_article(post_id):
    article = posts_par_id[post_id]
    auteur = users_par_id[article["userId"]]
    print("Titre   :", article["title"])
    print("Auteur  :", auteur["name"])
    print("Comment.:", nb_comm_par_post.get(post_id, 0))


afficher_article(1)

# Question 2 : utilisateur dont les articles ont reçu le plus de commentaires
total_par_user = {}
for p in articles:
    nb = nb_comm_par_post.get(p["id"], 0)
    total_par_user[p["userId"]] = total_par_user.get(p["userId"], 0) + nb

meilleur_id = None
for uid in total_par_user:
    if meilleur_id is None or total_par_user[uid] > total_par_user[meilleur_id]:
        meilleur_id = uid

print()
print(f"Le plus commenté : {users_par_id[meilleur_id]['name']} avec {total_par_user[meilleur_id]} commentaires")
# Remarque : sur JSONPlaceholder chaque article a exactement 5 commentaires et chaque
# utilisateur 10 articles, donc tout le monde est à égalité à 50. On garde le premier trouvé.

# Question 3 : domaines des e-mails des personnes qui ont commenté les articles de l'utilisateur 1
ids_articles_user1 = []
for p in articles:
    if p["userId"] == 1:
        ids_articles_user1.append(p["id"])

domaines = set()  # un set évite les doublons
for c in commentaires:
    if c["postId"] in ids_articles_user1:
        domaine = c["email"].split("@")[1]
        domaines.add(domaine)

print()
print("Domaines des commentateurs de l'utilisateur 1 :")
for d in sorted(domaines):
    print(" ", d)

# Question 4 : nombre de requêtes HTTP envoyées par cette version = 3
# (une version naïve qui appelle /posts/{id}/comments pour chaque article en ferait plus de 100)
