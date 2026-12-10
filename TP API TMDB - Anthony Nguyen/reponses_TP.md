# TP Utilisation d'une API (TMDB) – Réponses
Anthony Nguyen – M1

## Mise en place

J'ai créé un compte sur TMDB puis récupéré ma clé API dans Paramètres > API. Dans Postman j'ai créé une collection « TP API TMDB - Anthony Nguyen » avec deux variables :
- `base_url` = `https://api.themoviedb.org/3`
- `api_key` : laissée vide dans la collection. Ma vraie clé est dans un environnement Postman (« New Environment ») que je sélectionne en haut à droite. L'environnement est prioritaire sur la collection, et comme ça la clé ne se retrouve ni dans la doc publiée ni sur GitHub (voir l'exercice 7).

Toutes les requêtes sont des **GET** : on lit des données, on ne modifie rien sur le serveur. La clé est passée en paramètre `api_key` dans l'URL. J'ai aussi ajouté `language=fr-FR` pour avoir les titres et résumés en français.

Si la clé est fausse ou absente, l'API renvoie un **401** (non authentifié). Si l'ID n'existe pas (ex : `/movie/999999999`), on a un **404**. Quand tout va bien, c'est un **200**.

## Exercice 1.1 – Recherche d'un film par titre

`GET {{base_url}}/search/movie?api_key={{api_key}}&query=Inception&language=fr-FR`

La réponse est un objet JSON avec `page`, `total_pages`, `total_results` et un tableau `results`. Chaque film du tableau a notamment un `id`, un `title`, une `release_date`, un `overview` et une `vote_average`. Le premier résultat est bien Inception (2010), avec l'ID TMDB **27205**. On voit aussi d'autres titres qui contiennent le mot « Inception » (Inception: The Cobol Job, des parodies…).

## Exercice 1.2 – Recherche avec filtres multiples

`/search/movie` ne permet pas de filtrer sur la note, donc j'ai utilisé `/discover/movie` qui est fait pour ça :

`GET {{base_url}}/discover/movie?api_key={{api_key}}&language=fr-FR&primary_release_year=2010&vote_average.gte=7.5&vote_count.gte=1000&sort_by=vote_average.desc`

Paramètres utilisés :
- `primary_release_year=2010` : films sortis en 2010
- `vote_average.gte=7.5` : note supérieure ou égale à 7,5
- `vote_count.gte=1000` : au moins 1000 votes, sinon on récupère des films inconnus notés 10/10 par deux personnes
- `sort_by=vote_average.desc` : du mieux noté au moins bien noté

J'obtiens 23 films. En tête on retrouve Inception, Shutter Island, Senna et Incendies, et un peu plus bas Toy Story 3.

## Exercice 2 – Détails d'un film

À partir de l'exercice 1.1 je reprends l'ID 27205 :

`GET {{base_url}}/movie/27205?api_key={{api_key}}&language=fr-FR&append_to_response=credits`

On obtient le titre, la date de sortie (2010-07-15), le synopsis (`overview`), la durée (`runtime` : 148 min), les genres, le budget, la note… Les acteurs ne sont pas dans la réponse de base, c'est pour ça que j'ai ajouté `append_to_response=credits` : la liste des acteurs arrive dans `credits.cast` (Leonardo DiCaprio, Joseph Gordon-Levitt, Ken Watanabe, Tom Hardy…) sans faire une deuxième requête.

Le sujet parle d'ID IMDB : la réponse contient le champ `imdb_id` (`tt1375666`). Pour faire le chemin inverse (partir de l'ID IMDB), j'ai ajouté une deuxième requête :

`GET {{base_url}}/find/tt1375666?api_key={{api_key}}&external_source=imdb_id`

qui renvoie le film dans `movie_results` avec son ID TMDB 27205.

## Exercice 3 – Rechercher un acteur par nom

`GET {{base_url}}/search/person?api_key={{api_key}}&query=Leonardo DiCaprio&language=fr-FR`

(Postman encode tout seul l'espace en `%20`.) Le premier résultat est Leonardo DiCaprio, ID TMDB **6193**, avec `known_for_department: "Acting"` et quelques films connus dans `known_for`.

## Exercice 4 – Filmographie d'un acteur

`GET {{base_url}}/person/6193/movie_credits?api_key={{api_key}}&language=fr-FR`

La réponse contient deux tableaux :
- `cast` : les films dans lesquels il joue, avec le nom du personnage dans `character`
- `crew` : les films où il a un autre rôle (producteur par exemple)

C'est ici que je récupère les IDs des films pour l'exercice 6.

## Exercice 5 – Films populaires

`GET {{base_url}}/movie/popular?api_key={{api_key}}&language=fr-FR&page=1`

L'API renvoie 20 films par page et on ne peut pas changer ce nombre. Pour avoir les 30 films les plus populaires il faut donc deux requêtes : `page=1` (films 1 à 20) et `page=2` (films 21 à 40), dont on garde les 10 premiers.

Le classement se fait sur le champ `popularity`, qui n'est pas la note : c'est un score calculé par TMDB à partir des vues, des votes, des ajouts en favoris… du moment. On y trouve donc surtout des films récents ou qui sortent en salle, et la liste change d'un jour à l'autre.

## Exercice 6 – Comparaison des notes des films de DiCaprio

1. ID de l'acteur : 6193 (exercice 3)
2. Films récupérés avec `/person/6193/movie_credits` (exercice 4)
3. IDs retenus : 27205, 597, 1422, 11324, 106646, 68718, 640, 281957
4. Une requête `GET /movie/{id}` par film, en relevant `vote_average`

Relevé du 10/12/2026 :

| Film | ID | Note TMDB (`vote_average`) | Nombre de votes (`vote_count`) |
|---|---|---|---|
| Inception | 27205 | 8,373 | 40 968 |
| Django Unchained | 68718 | 8,194 | 29 131 |
| Shutter Island | 11324 | 8,194 | 26 980 |
| Les Infiltrés | 1422 | 8,160 | 17 067 |
| Le Loup de Wall Street | 106646 | 8,027 | 27 115 |
| Arrête-moi si tu peux | 640 | 7,978 | 18 013 |
| Titanic | 597 | 7,900 | 28 229 |
| The Revenant | 281957 | 7,543 | 20 050 |

**Réponse : les trois films les mieux notés sont Inception (8,373), Django Unchained et Shutter Island (8,194 tous les deux).** Django Unchained et Shutter Island sont à égalité. J'ai mis Django devant parce qu'il a plus de votes. Les Infiltrés arrive juste après avec 8,16. Les notes évoluent avec les nouveaux votes, donc l'ordre peut un peu changer selon le jour où on lance les requêtes.

Remarque : le sujet parle de « note IMDB », mais l'API TMDB donne la note des utilisateurs TMDB (`vote_average`, sur 10) et un indice `popularity`. Ce sont deux choses différentes : Titanic par exemple a une popularité élevée mais n'est pas dans le top 3 des notes.

## Exercice 7 – Documentation Postman

Chaque dossier et chaque requête de la collection a une description (onglet Docs) : endpoint, paramètres, ce qu'on trouve dans la réponse. Postman s'en sert pour générer la documentation.

Étapes pour la publier :
1. Vérifier que la variable `api_key` de la collection est vide (ma clé est seulement dans l'environnement local), sinon elle apparaîtrait dans la doc publique.
2. Ouvrir la collection dans Postman puis cliquer sur **Publish docs site**.
3. Postman redirige vers **Fern**, l'outil qu'il utilise maintenant pour publier les docs (on n'obtient plus une adresse en documenter.getpostman.com comme avant).
4. Choisir un titre et un nom de domaine (`tp-api-tmdb-anthony-nguyen`), garder le reste par défaut et publier. Le déploiement prend 1 à 3 minutes : pendant ce temps l'adresse renvoie un 503, puis la page s'affiche.

**Question : est-ce que mon URL est bien publiée et accessible depuis le web ?**
Oui. Je l'ai ouverte en navigation privée, donc sans être connecté : la page s'affiche avec les exercices et la description de chaque requête, et ma clé API n'apparaît nulle part. Le serveur répond 200, la doc est donc accessible à n'importe qui qui a le lien.

URL de ma documentation : https://tp-api-tmdb-anthony-nguyen.docs.buildwithfern.com

## Export

La collection est exportée au format Postman Collection v2.1 (clic droit sur la collection > Export) et jointe au rendu.
