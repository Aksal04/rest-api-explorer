import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)
print(reponse.json())
print(type(reponse.json()))

#Q2
utilisateur = reponse.json()

print("Nom :", utilisateur["name"])
print("E-mail :", utilisateur["email"])
print("Ville :", utilisateur["address"]["city"])

#Q3
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur dont l'id est user_id."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()
# Test de la fonction
user3 = get_user(3)
print("Utilisateur 3 :", user3["name"], "-", user3["email"])

#Q4
utilisateurs = requests.get(f"{BASE_URL}/users").json()
print("Type :", type(utilisateurs))
print("Nombre d'utilisateurs :", len(utilisateurs))

for u in utilisateurs:
    print(f"[{u['id']}] {u['name']} – {u['company']['name']}")