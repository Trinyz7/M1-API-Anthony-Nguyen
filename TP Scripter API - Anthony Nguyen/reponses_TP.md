# TP Scripter avec une API REST (JSONPlaceholder) – Réponses
Anthony Nguyen – M1

Un fichier par exercice : `ex1.py` à `ex5.py`, plus `blog.py` (exercice 4) et `api.py` + `rapport.py` (exercice 6). Chaque script se lance avec `python exN.py`. Il faut seulement la bibliothèque `requests` (`pip install requests`).

## Exercice 1 – Première requête GET

- `reponse.json()` renvoie un **dict** pour `/users/1`, car l'API renvoie un seul objet JSON `{ ... }`. Pour `/users`, on obtient une **liste de dict**, car l'API renvoie un tableau `[ ... ]`.
- La ville n'est pas directement dans l'utilisateur, elle est dans le sous-objet `address` : `utilisateur["address"]["city"]`. Même chose pour l'entreprise : `u["company"]["name"]`.

Résultat :
```
[1] Leanne Graham - Romaguera-Crona
[2] Ervin Howell - Deckow-Crist
...
[10] Clementina DuBuque - Hoeger LLC
```

## Exercice 2 – Paramètres de requête et filtrage

- Avec `params={"userId": 3, "completed": "true"}`, requests construit l'URL `https://jsonplaceholder.typicode.com/todos?userId=3&completed=true`.
- Utilisateur 5 : **12 tâches terminées, 8 non terminées**.
- Pourcentages de tâches terminées : entre 30 % (Patricia Lebsack, Mrs. Dennis Schulist) et 60 % (Chelsey Dietrich, Clementina DuBuque). Les deux méthodes donnent les mêmes résultats.
- Temps mesurés chez moi : **méthode a) ≈ 0,77 s** (10 requêtes) contre **méthode b) ≈ 0,10 s** (1 requête).

  Chaque requête HTTP coûte un aller-retour sur le réseau jusqu'au serveur, ce qui est beaucoup plus long que le calcul en Python. La méthode a) paie ce coût 10 fois et la méthode b) une seule fois, même si elle télécharge un peu plus de données d'un coup.
- Articles 11 à 20 : `params={"_limit": 10, "_page": 2}`.

## Exercice 3 – Combiner plusieurs ressources

- `afficher_article(1)` affiche bien le titre « sunt aut facere repellat provident occaecati... », l'auteur Leanne Graham et 5 commentaires.
- Utilisateur le plus commenté : **Leanne Graham avec 50 commentaires**. En réalité, tous les utilisateurs sont à égalité : sur JSONPlaceholder, chacun a 10 articles et chaque article a 5 commentaires. Mon script garde le premier trouvé.
- Domaines des commentateurs de l'utilisateur 1 : 50 domaines différents, de `albertha.name` à `yasmin.io`. J'ai utilisé un `set` pour enlever les doublons, puis `sorted()` pour le tri.
- Optimisation : le script appelle `/users`, `/posts` et `/comments` une seule fois au début, puis fait les liens en Python avec des dictionnaires (comme une jointure en SQL). Il envoie donc **3 requêtes HTTP**. Une version naïve qui appellerait `/posts/{id}/comments` pour chaque article en ferait plus de 100.

## Exercice 4 – Créer, modifier, supprimer

- **POST** : code **201 Created**, id attribué **101**. Ce n'est pas 200, car 201 indique en plus qu'une nouvelle ressource a été créée. L'id vaut 101 parce qu'il y a déjà 100 articles. Comme l'API ne fait que simuler, l'id est toujours 101.
- **PUT vs PATCH** en n'envoyant que le titre :
  - PUT répond `{'title': 'Titre modifié', 'id': 1}` : **`body` et `userId` disparaissent**, car PUT remplace la ressource entière par ce qu'on envoie.
  - PATCH répond avec `userId`, `id`, le nouveau `title` et l'ancien `body` : seul le titre a changé.
- **DELETE** : code **200** et un corps vide `{}`.
- `blog.py` : je lis les arguments avec `sys.argv`. Pour « modifier », j'ai utilisé PATCH, puisqu'on ne change que le titre.
  ```
  python blog.py lire 5
  python blog.py creer "Titre" "Contenu"
  python blog.py modifier 5 "Nouveau titre"
  python blog.py supprimer 5
  ```
- En-tête : `reponse.request.headers` contient bien `'Content-Type': 'application/json; charset=UTF-8'`.

## Exercice 5 – Gérer les erreurs

- `/users/999` renvoie un **404**, et `reponse.json()` renvoie un objet vide `{}`. Il n'y a pas d'erreur Python, il faut donc penser à vérifier le code soi-même.
- `get_user()` utilise `raise_for_status()` dans un `try/except requests.exceptions.HTTPError` et renvoie `None` avec un message si l'utilisateur n'existe pas.
- Pour simuler un timeout, j'ai mis `timeout=0.001` : le serveur n'a pas le temps de répondre.
- `appel_api(url, tentatives=3)` réessaie après 1 s, puis 2 s (puis 4 s s'il y avait une 4e tentative). Elle ne réessaie pas sur un 404, puisque la ressource n'existera pas plus au deuxième essai.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | Code **404** (`HTTPError` avec `raise_for_status()`) | Message « n'existe pas », renvoie `None`, pas de nouvel essai |
| Serveur injoignable | `requests.exceptions.ConnectionError` | Message d'erreur, nouvel essai après 1 s puis 2 s, puis abandon |
| Réponse trop lente | `requests.exceptions.Timeout` (avec `timeout=2`) | Message d'erreur, nouvel essai comme pour une panne réseau |
| Erreur serveur | Code **5xx** (500, 502, 503…) | Nouvel essai avec attente croissante, puis abandon |

## Exercice 6 – Rapport d'activité

`api.py` contient la fonction `appel_api(route)` de l'exercice 5, adaptée : timeout de 2 s, nouveaux essais en cas d'erreur réseau ou 5xx, renvoie `None` si ça échoue, et un compteur de requêtes. `rapport.py` l'importe, calcule les statistiques puis écrit `rapport.csv` et `rapport.json`.

Résultat dans le terminal :
```
Rapport généré : rapport.csv et rapport.json
Utilisateur le plus actif : Chelsey Dietrich
Taux moyen de tâches terminées : 45.0 %
Nombre de requêtes HTTP envoyées : 5
```

Respect des contraintes :
- **5 requêtes au total** (`/users`, `/posts`, `/comments`, `/todos`, `/albums`), une par route.
- **Aucun id ni nombre d'utilisateurs en dur** : on boucle sur la liste renvoyée par `/users`. Les commentaires reçus sont retrouvés en passant par l'article (`postId` → `userId`).
- **Si l'API est injoignable**, `appel_api` renvoie `None` après 3 essais. `rapport.py` le vérifie après chaque route, affiche « L'API est injoignable, le rapport n'a pas pu être généré » et s'arrête avec `sys.exit(1)`. Je l'ai testé en changeant l'URL par une adresse qui n'existe pas.

Remarques :
- Le tri par commentaires reçus ne change rien ici, car tout le monde en a 50. Il en va de même pour les articles (10), les tâches (20) et les albums (10). Pour « le plus actif », j'ai donc pris le meilleur taux de tâches terminées. Chelsey Dietrich et Clementina DuBuque sont à égalité à 60 % ; le script garde le premier trouvé.
- Je n'ai pas fait la partie « pour aller plus loin » (`--user`, `--format`) ni les bonus.
