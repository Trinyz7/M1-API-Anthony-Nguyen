# Exercice 6 : module qui regroupe les appels à l'API
# (reprend la gestion des erreurs de l'exercice 5)
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2

# Compteur du nombre de requêtes HTTP envoyées, affiché à la fin du rapport
nb_requetes = 0


# Fait un GET sur BASE_URL + route et renvoie le JSON, ou None en cas d'échec.
# Réessaie en cas d'erreur réseau ou d'erreur serveur 5xx (attente 1 s, puis 2 s, puis 4 s...).
def appel_api(route, tentatives=3):
    global nb_requetes  # pour pouvoir modifier le compteur défini plus haut
    url = BASE_URL + route
    attente = 1

    for essai in range(1, tentatives + 1):
        try:
            nb_requetes += 1
            reponse = requests.get(url, timeout=TIMEOUT)

            if reponse.status_code == 200:
                return reponse.json()
            if reponse.status_code < 500:
                # 404 ou autre erreur client : inutile de réessayer
                print(f"Erreur {reponse.status_code} sur {url}")
                return None
            print(f"Erreur serveur {reponse.status_code} sur {url}")

        except requests.exceptions.ConnectionError:
            print(f"Essai {essai} : serveur injoignable ({url})")
        except requests.exceptions.Timeout:
            print(f"Essai {essai} : le serveur met trop de temps à répondre ({url})")

        if essai < tentatives:
            time.sleep(attente)
            attente = attente * 2

    return None
