# Exercice 6 : module qui regroupe les appels à l'API
# (reprend la gestion des erreurs de l'exercice 5)
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2

# Compteur du nombre de requêtes HTTP envoyées, pour le résumé du rapport
nb_requetes = 0


class ApiInjoignable(Exception):
    """Levée quand l'API ne répond pas après plusieurs essais."""
    pass


def appel_api(route, tentatives=3):
    """Fait un GET sur BASE_URL + route et renvoie le JSON.
    Réessaie en cas d'erreur réseau ou d'erreur 5xx (attente 1 s, 2 s, 4 s...)."""
    global nb_requetes
    url = BASE_URL + route
    attente = 1

    for essai in range(1, tentatives + 1):
        try:
            nb_requetes += 1
            reponse = requests.get(url, timeout=TIMEOUT)
            if reponse.status_code < 500:
                reponse.raise_for_status()  # un 404 lève une HTTPError, sans nouvel essai
                return reponse.json()
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            pass  # erreur réseau : on réessaie

        if essai < tentatives:
            time.sleep(attente)
            attente = attente * 2

    raise ApiInjoignable(f"Impossible de joindre {url} après {tentatives} tentatives")


# Une fonction par route
def get_users():
    return appel_api("/users")


def get_posts():
    return appel_api("/posts")


def get_comments():
    return appel_api("/comments")


def get_todos():
    return appel_api("/todos")


def get_albums():
    return appel_api("/albums")
