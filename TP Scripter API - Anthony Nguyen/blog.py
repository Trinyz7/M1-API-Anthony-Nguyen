# Exercice 4, question 4 : petit client en ligne de commande
#
# Utilisation :
#   python blog.py lire 5
#   python blog.py creer "Titre" "Contenu"
#   python blog.py modifier 5 "Nouveau titre"
#   python blog.py supprimer 5
import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}


def lire(post_id):
    reponse = requests.get(f"{BASE_URL}/posts/{post_id}")
    print("Code :", reponse.status_code)
    if reponse.status_code == 404:
        print("Cet article n'existe pas")
        return
    article = reponse.json()
    print("Titre :", article["title"])
    print("Contenu :", article["body"])


def creer(titre, contenu):
    article = {"title": titre, "body": contenu, "userId": 1}
    reponse = requests.post(f"{BASE_URL}/posts", json=article, headers=HEADERS)
    print("Code :", reponse.status_code)
    print("Article créé :", reponse.json())


def modifier(post_id, nouveau_titre):
    # PATCH car on ne change que le titre
    reponse = requests.patch(f"{BASE_URL}/posts/{post_id}", json={"title": nouveau_titre}, headers=HEADERS)
    print("Code :", reponse.status_code)
    print("Article modifié :", reponse.json())


def supprimer(post_id):
    reponse = requests.delete(f"{BASE_URL}/posts/{post_id}")
    print("Code :", reponse.status_code)
    print("Article", post_id, "supprimé")


def afficher_aide():
    print("Utilisation :")
    print('  python blog.py lire <id>')
    print('  python blog.py creer "Titre" "Contenu"')
    print('  python blog.py modifier <id> "Nouveau titre"')
    print('  python blog.py supprimer <id>')


# sys.argv contient les mots tapés dans le terminal : ["blog.py", "lire", "5"]
if len(sys.argv) < 2:
    afficher_aide()
else:
    commande = sys.argv[1]
    if commande == "lire" and len(sys.argv) == 3:
        lire(sys.argv[2])
    elif commande == "creer" and len(sys.argv) == 4:
        creer(sys.argv[2], sys.argv[3])
    elif commande == "modifier" and len(sys.argv) == 4:
        modifier(sys.argv[2], sys.argv[3])
    elif commande == "supprimer" and len(sys.argv) == 3:
        supprimer(sys.argv[2])
    else:
        afficher_aide()
