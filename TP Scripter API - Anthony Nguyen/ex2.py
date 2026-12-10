# Exercice 2 : paramètres de requête et filtrage
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Question 1 : afficher l'URL réellement appelée
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print("URL appelée :", reponse.url)
# requests ajoute tout seul ?userId=3&completed=true à la fin de l'URL

# Question 2 : tâches de l'utilisateur n°5
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 5})
taches = reponse.json()

terminees = 0
non_terminees = 0
for t in taches:
    if t["completed"]:
        terminees += 1
    else:
        non_terminees += 1

print()
print(f"Utilisateur 5 : {terminees} tâches terminées, {non_terminees} non terminées")

# Question 3 : pourcentage de tâches terminées pour chaque utilisateur
# On récupère la liste des utilisateurs pour ne pas écrire les ids en dur
utilisateurs = requests.get(f"{BASE_URL}/users").json()

# a) une requête filtrée par utilisateur (10 appels)
print()
print("Méthode a) une requête par utilisateur")
debut = time.time()
for u in utilisateurs:
    taches_u = requests.get(f"{BASE_URL}/todos", params={"userId": u["id"]}).json()
    nb_terminees = 0
    for t in taches_u:
        if t["completed"]:
            nb_terminees += 1
    pourcentage = nb_terminees / len(taches_u) * 100
    print(f"  {u['name']} : {pourcentage:.1f} %")
duree_a = time.time() - debut

# b) une seule requête /todos, puis regroupement en Python
print()
print("Méthode b) une seule requête puis regroupement")
debut = time.time()
toutes_les_taches = requests.get(f"{BASE_URL}/todos").json()

# dictionnaire userId -> [nombre de tâches, nombre de tâches terminées]
compteurs = {}
for t in toutes_les_taches:
    uid = t["userId"]
    if uid not in compteurs:
        compteurs[uid] = [0, 0]
    compteurs[uid][0] += 1
    if t["completed"]:
        compteurs[uid][1] += 1

for u in utilisateurs:
    total, nb_terminees = compteurs[u["id"]]
    pourcentage = nb_terminees / total * 100
    print(f"  {u['name']} : {pourcentage:.1f} %")
duree_b = time.time() - debut

print()
print(f"Durée méthode a) : {duree_a:.2f} s")
print(f"Durée méthode b) : {duree_b:.2f} s")
# Explication : chaque requête HTTP a un coût fixe (aller-retour réseau jusqu'au serveur),
# bien plus long que le calcul en Python. La méthode a) paie ce coût 10 fois, la b) une seule fois,
# même si elle télécharge un peu plus de données.

# Question 4 : articles 11 à 20 (page 2, 10 par page)
reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
print()
print("URL appelée :", reponse.url)
for article in reponse.json():
    print(f"  [{article['id']}] {article['title']}")
