# Exercice 6 : 
import api  
import csv
import json
import sys


#Chargement : une seule requête par route (5 au total)
# Si l'API est injoignable, on s'arrête proprement avec un message.
try:
    users = api.get_ressource("users")
    posts = api.get_ressource("posts")
    comments = api.get_ressource("comments")
    todos = api.get_ressource("todos")
    albums = api.get_ressource("albums")
except api.APIIndisponible as erreur:
    print("Erreur : l'API est injoignable.", erreur)
    print("Le rapport n'a pas pu être généré.")
    sys.exit(1)



# Nombre de commentaires par article : {post_id: nombre}
commentaires_par_article = {}
for c in comments:
    pid = c["postId"]
    commentaires_par_article[pid] = commentaires_par_article.get(pid, 0) + 1

lignes = []   
for user in users:
    uid = user["id"]

    # Articles de cet utilisateur
    ses_articles = [p for p in posts if p["userId"] == uid]

    # Commentaires reçus = somme des commentaires de chacun de ses articles
    nb_commentaires = 0
    for p in ses_articles:
        nb_commentaires += commentaires_par_article.get(p["id"], 0)

    # Tâches et taux de tâches terminées
    ses_taches = [t for t in todos if t["userId"] == uid]
    terminees = len([t for t in ses_taches if t["completed"]])
    taux = round(terminees / len(ses_taches) * 100, 1)

    # Albums
    nb_albums = len([a for a in albums if a["userId"] == uid])

    lignes.append({
        "id": uid,
        "nom": user["name"],
        "ville": user["address"]["city"],
        "articles": len(ses_articles),
        "commentaires_recus": nb_commentaires,
        "taches": len(ses_taches),
        "taux_termine": taux,
        "albums": nb_albums,
    })

# Tri par nombre de commentaires reçus, du plus grand au plus petit
lignes.sort(key=lambda l: l["commentaires_recus"], reverse=True)

#Export CSV
colonnes = ["id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"]
with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=colonnes)
    writer.writeheader()    
    writer.writerows(lignes)  
print("Fichier rapport.csv créé.")

#Export JSON
with open("rapport.json", "w", encoding="utf-8") as f:
    json.dump(lignes, f, indent=4, ensure_ascii=False)
print("Fichier rapport.json créé.")


#Résumé dans le terminal 
# Utilisateur le plus actif : le plus d'activité au total
# (articles + commentaires reçus + tâches terminées + albums)
def score(l):
    taches_terminees = l["taches"] * l["taux_termine"] / 100
    return l["articles"] + l["commentaires_recus"] + taches_terminees + l["albums"]

plus_actif = max(lignes, key=score)
moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)

print("\n===== Résumé =====")
print(f"Utilisateur le plus actif      : {plus_actif['nom']}")
print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
print(f"Requêtes HTTP envoyées         : {api.nb_requetes}")