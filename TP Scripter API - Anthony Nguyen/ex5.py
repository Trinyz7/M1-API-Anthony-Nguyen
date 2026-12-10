# Exercice 5 : gérer les erreurs
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2  # délai maximal en secondes pour toutes les requêtes

# Question 1 : utilisateur qui n'existe pas
reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
print("Code pour /users/999 :", reponse.status_code)
print("Contenu :", reponse.json())
# -> 404 et un objet JSON vide {}


# Question 2 : get_user renvoie None si l'utilisateur n'existe pas
def get_user(user_id):
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()  # lève une exception HTTPError si le code est 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Erreur : l'utilisateur {user_id} n'existe pas (code {reponse.status_code})")
        return None


print()
print("get_user(1) :", get_user(1)["name"])
print("get_user(999) :", get_user(999))

# Question 3 : panne réseau simulée avec une adresse qui n'existe pas
print()
try:
    requests.get("https://jsonplaceholder.invalid/users", timeout=TIMEOUT)
except requests.exceptions.ConnectionError:
    print("Erreur : serveur injoignable, vérifiez la connexion ou l'adresse")

# Question 4 : timeout
# Pour provoquer l'erreur on met un délai ridiculement court (1 milliseconde)
print()
try:
    requests.get(f"{BASE_URL}/comments", timeout=0.001)
except requests.exceptions.Timeout:
    print("Erreur : le serveur a mis trop de temps à répondre")


# Question 5 : appel avec plusieurs tentatives
def appel_api(url, tentatives=3):
    attente = 1  # 1 s, puis 2 s, puis 4 s...
    for essai in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)

            # Erreur serveur (5xx) : on réessaie
            if reponse.status_code >= 500:
                print(f"  Essai {essai} : erreur serveur {reponse.status_code}")
            else:
                # Succès, ou erreur client comme 404 : inutile de réessayer,
                # la ressource n'existera pas plus au 2e essai
                return reponse

        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            print(f"  Essai {essai} : erreur réseau ({type(e).__name__})")

        if essai < tentatives:
            print(f"  Nouvel essai dans {attente} s...")
            time.sleep(attente)
            attente = attente * 2

    print("  Échec après", tentatives, "tentatives")
    return None


print()
print("appel_api sur une ressource qui existe :")
r = appel_api(f"{BASE_URL}/users/1")
print("  ->", r.status_code)

print("appel_api sur un 404 (pas de nouvel essai) :")
r = appel_api(f"{BASE_URL}/users/999")
print("  ->", r.status_code)

print("appel_api sur un serveur injoignable :")
r = appel_api("https://jsonplaceholder.invalid/users")
print("  ->", r)
