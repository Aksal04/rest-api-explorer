# Exo4
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

#Qu1 
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)

print("Code de retour :", reponse.status_code)
print("Id attribué :", reponse.json()["id"])
print("Réponse complète :", reponse.json())

# On obtient 201 (Created) et non 200 (OK) : 201 indique précisément qu'une
# nouvelle ressource a été créée sur le serveur, ce qui est le rôle de POST.

#Q2a : remplacer entièrement l'article 1 avec PUT
article_complet = {"id": 1, "title": "Titre remplacé", "body": "Contenu remplacé", "userId": 1}
reponse = requests.put(f"{BASE_URL}/posts/1", json=article_complet, headers=HEADERS)
print("\nPUT complet :", reponse.status_code, reponse.json())

#Q2b : comparer PUT et PATCH en n'envoyant QUE le titre
rep_put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"})
print("\nPUT (titre seul)   :", rep_put.json())

rep_patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"})
print("PATCH (titre seul) :", rep_patch.json())

# Avec PUT, si on n'envoie que le titre, les champs body et userId disparaissent :
# PUT remplace TOUTE la ressource par ce qu'on envoie.
# Avec PATCH, seul le titre est modifié : body et userId sont conservés.

#Question 3: supprimer l'article 1 avec DELETE
reponse = requests.delete(f"{BASE_URL}/posts/1")
print("\nDELETE - code de retour :", reponse.status_code)
print("DELETE - corps de la réponse :", reponse.json())


#Q5 :vérifier que l'en-tête est bien envoyé
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("\nContent-Type envoyé :", reponse.request.headers["Content-Type"])