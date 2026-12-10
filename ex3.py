# Exercice 3 :

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


utilisateurs = requests.get(f"{BASE_URL}/users").json()
articles = requests.get(f"{BASE_URL}/posts").json()
commentaires = requests.get(f"{BASE_URL}/comments").json()

user_par_id = {}         
for u in utilisateurs:
    user_par_id[u["id"]] = u

article_par_id = {}        
auteur_de_article = {}     
for a in articles:
    article_par_id[a["id"]] = a
    auteur_de_article[a["id"]] = a["userId"]


#Q1 
def afficher_article(post_id):
    article = article_par_id[post_id]
    auteur = user_par_id[article["userId"]]
    nb_commentaires = 0
    for c in commentaires:
        if c["postId"] == post_id:
            nb_commentaires += 1

    print("Titre :", article["title"])
    print("Auteur :", auteur["name"])
    print("Comment.:", nb_commentaires)


afficher_article(1)

#Q2:utilisateur ayant reçu le plus de commentaires
total_par_user = {}
for u in utilisateurs:
    total_par_user[u["id"]] = 0

for c in commentaires:
    auteur = auteur_de_article[c["postId"]]
    total_par_user[auteur] += 1

print("\nCommentaires reçus par utilisateur :")
for u in utilisateurs:
    print(f"  {u['name']} : {total_par_user[u['id']]}")

maximum = max(total_par_user.values())
gagnants = []
for u in utilisateurs:
    if total_par_user[u["id"]] == maximum:
        gagnants.append(u["name"])

if len(gagnants) == 1:
    print(f"Le plus commenté : {gagnants[0]} avec {maximum} commentaires")
else:
    print(f"Égalité entre {len(gagnants)} utilisateurs avec {maximum} commentaires chacun")

#Q3 : domaines des e-mails ayant commenté les articles de l'utilisateur 1 
domaines = set()   
for c in commentaires:
    if auteur_de_article[c["postId"]] == 1:
        domaine = c["email"].split("@")[1]  
        domaines.add(domaine)

print("\nDomaines (utilisateur 1) :")
for d in sorted(domaines):
    print(" ", d)
print("Nombre de domaines différents :", len(domaines))

