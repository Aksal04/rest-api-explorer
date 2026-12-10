# TP2 – Scripter avec une API REST (JSONPlaceholder)

## Installation
```
pip install requests
```

## Fichiers
| Fichier | Exercice |
|---|---|
| ex1.py | 1 – Première requête GET |
| ex2.py | 2 – Paramètres de requête et filtrage |
| ex3.py | 3 – Combiner plusieurs ressources |
| ex4.py + blog.py | 4 – Créer, modifier, supprimer |
| ex5.py | 5 – Gérer les erreurs |
| api.py + rapport.py | 6 – Rapport d'activité (génère rapport.csv et rapport.json) |

## Réponses
- **Ex 1 :** `reponse.json()` renvoie un dictionnaire (`dict`).
- **Ex 2 :** utilisateur 5 : 20 tâches, 12 terminées, 8 non terminées. Méthode a (10 requêtes) : environ 3,3 s ; méthode b (1 requête) : environ 0,3 s. La méthode a additionne 10 allers-retours réseau, la méthode b n'en fait qu'un et regroupe les données en mémoire.
- **Ex 3 :** tous les utilisateurs sont à égalité avec 50 commentaires (10 articles × 5). L'utilisateur 1 a reçu des commentaires de 50 domaines différents. Version optimisée : 3 requêtes HTTP.
- **Ex 4 :** POST renvoie 201 (Created), car une nouvelle ressource est créée (id 101). Un PUT avec seulement le titre fait disparaître `body` et `userId` ; PATCH les conserve. DELETE renvoie 200 et `{}`.
- **Ex 5 :** `/users/999` renvoie 404 et `{}`.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | Code 404 (HTTPError) | Message clair, renvoie None, pas de nouvel essai |
| Serveur injoignable | ConnectionError | Nouveaux essais (1 s, 2 s, 4 s), puis None |
| Réponse trop lente | Timeout | Nouveaux essais (1 s, 2 s, 4 s), puis None |
| Erreur serveur | Code 5xx | Nouveaux essais (1 s, 2 s, 4 s), puis None |

- **Ex 6 :** 5 requêtes HTTP (une par route). Taux moyen de tâches terminées : 45,0 %. Utilisateur le plus actif (articles + commentaires reçus + tâches terminées + albums) : Chelsey Dietrich, à égalité avec Clementina DuBuque (60 % de tâches terminées). Le script s'arrête proprement avec un message si l'API est injoignable.
