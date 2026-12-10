# Exercice 1 : première requête GET
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Point de départ : on récupère l'utilisateur n°1
reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)
print(reponse.json())

# Question 1 : type renvoyé par reponse.json()
# -> un dict, car l'API renvoie un objet JSON { ... } pour un seul utilisateur
print("Type de reponse.json() :", type(reponse.json()))

# Question 2 : nom, e-mail et ville de l'utilisateur n°1
utilisateur = reponse.json()
print()
print("Nom   :", utilisateur["name"])
print("Email :", utilisateur["email"])
print("Ville :", utilisateur["address"]["city"])  # la ville est dans le sous-dictionnaire address


# Question 3 : fonction qui renvoie le dictionnaire d'un utilisateur
def get_user(user_id):
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


print()
print("get_user(2) :", get_user(2)["name"])

# Question 4 : liste de tous les utilisateurs
# Ici reponse.json() renvoie une liste de dictionnaires
reponse = requests.get(f"{BASE_URL}/users")
utilisateurs = reponse.json()

print()
for u in utilisateurs:
    print(f"[{u['id']}] {u['name']} - {u['company']['name']}")
