# Exercice 2 
import requests
import time
#Q1
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Question 1 : vérifier l'URL construite par requests ---
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print("URL appelée :", reponse.url)
print("Nombre de tâches reçues :", len(reponse.json()))

#Q2
taches = requests.get(f"{BASE_URL}/todos", params={"userId": 5}).json()

terminees = 0
non_terminees = 0
for tache in taches:
    if tache["completed"]:
        terminees += 1          # += 1 veut dire "ajoute 1"
    else:
        non_terminees += 1

print("Utilisateur 5 :", len(taches), "tâches")
print("  Terminées :", terminees)
print("  Non terminées :", non_terminees)

#Q3a : une requête par utilisateur (10 appels)
utilisateurs = requests.get(f"{BASE_URL}/users").json()

debut = time.perf_counter()
print("\nMéthode a :")
for u in utilisateurs:
    taches_u = requests.get(f"{BASE_URL}/todos", params={"userId": u["id"]}).json()
    nb_terminees = 0
    for t in taches_u:
        if t["completed"]:
            nb_terminees += 1
    pourcentage = nb_terminees / len(taches_u) * 100
    print(f"  {u['name']} : {pourcentage:.1f} %")
duree_a = time.perf_counter() - debut

#Q3b
debut = time.perf_counter()
toutes = requests.get(f"{BASE_URL}/todos").json()  

compteur = {}   
for t in toutes:
    uid = t["userId"]
    if uid not in compteur:
        compteur[uid] = [0, 0]
    compteur[uid][0] += 1
    if t["completed"]:
        compteur[uid][1] += 1

print("\nMéthode b :")
for u in utilisateurs:
    total, terminees_u = compteur[u["id"]]
    print(f"  {u['name']} : {terminees_u / total * 100:.1f} %")
duree_b = time.perf_counter() - debut

#Q4
print(f"\nMéthode a (10 requêtes) : {duree_a:.3f} s")
print(f"Méthode b (1 requête)   : {duree_b:.3f} s")

# Explication : la méthode a envoie 10 requêtes HTTP, et chacune attend un aller-retour
# complet avec le serveur (environ 0,3 s), donc ces temps s'additionnent.
# La méthode b ne fait qu'une seule requête, et le regroupement en Python se fait
# en mémoire presque instantanément, d'où un temps environ 10 fois plus court.

#Q5
reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
print("\nURL appelée :", reponse.url)
for article in reponse.json():
    print(f"[{article['id']}] {article['title']}")