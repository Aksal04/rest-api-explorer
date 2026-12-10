# Exercice 4, question 4 : client en ligne de commande pour les articles
import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def lire(post_id):
    article = requests.get(f"{BASE_URL}/posts/{post_id}").json()
    print("Titre :", article["title"])
    print("Contenu :", article["body"])


def creer(titre, contenu):
    donnees = {"title": titre, "body": contenu, "userId": 1}
    reponse = requests.post(f"{BASE_URL}/posts", json=donnees)
    print("Article créé, code", reponse.status_code, ":", reponse.json())


def modifier(post_id, nouveau_titre):
    # PATCH : on change seulement le titre, le reste est conservé
    reponse = requests.patch(f"{BASE_URL}/posts/{post_id}", json={"title": nouveau_titre})
    print("Article modifié, code", reponse.status_code, ":", reponse.json())


def supprimer(post_id):
    reponse = requests.delete(f"{BASE_URL}/posts/{post_id}")
    print("Article", post_id, "supprimé, code", reponse.status_code)


# --- Programme principal : on regarde la commande tapée ---
if len(sys.argv) < 2:
    print("Utilisation : python blog.py lire|creer|modifier|supprimer ...")
    sys.exit(1)

commande = sys.argv[1]

if commande == "lire":
    lire(sys.argv[2])
elif commande == "creer":
    creer(sys.argv[2], sys.argv[3])
elif commande == "modifier":
    modifier(sys.argv[2], sys.argv[3])
elif commande == "supprimer":
    supprimer(sys.argv[2])
else:
    print("Commande inconnue :", commande)