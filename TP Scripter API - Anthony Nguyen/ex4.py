# Exercice 4 : créer, modifier, supprimer
# Rappel : JSONPlaceholder fait semblant d'enregistrer, rien n'est vraiment modifié côté serveur.
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

# Question 1 : créer un article avec POST
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("POST code :", reponse.status_code)
print("id attribué :", reponse.json()["id"])
# On obtient 201 Created et pas 200 : la requête a réussi ET une nouvelle ressource a été créée.
# L'id vaut toujours 101 (il y a 100 articles, le "nouveau" serait le 101e).

# Question 2 : PUT puis PATCH sur l'article n°1, en n'envoyant que le titre
print()
reponse_put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Titre modifié"}, headers=HEADERS)
print("PUT   :", reponse_put.status_code, reponse_put.json())

reponse_patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Titre modifié"}, headers=HEADERS)
print("PATCH :", reponse_patch.status_code, reponse_patch.json())
# PUT remplace tout l'article par ce qu'on envoie : body et userId disparaissent, il ne reste que title et id.
# PATCH ne modifie que le titre : body et userId sont toujours là.

# Question 3 : supprimer l'article n°1
print()
reponse = requests.delete(f"{BASE_URL}/posts/1")
print("DELETE code :", reponse.status_code)
print("Corps :", reponse.json())
# On obtient 200 et un objet vide {}.

# Question 5 : vérifier que l'en-tête Content-Type est bien envoyé
print()
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("En-têtes envoyés :", reponse.request.headers)
print("Content-Type :", reponse.request.headers["Content-Type"])

# La question 4 (client en ligne de commande) est dans blog.py
