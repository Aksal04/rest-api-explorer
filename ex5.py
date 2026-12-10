# Exercice 5 
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2  


# Q1
print("Question 1 :")
reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
print("Code de retour :", reponse.status_code)   # 404 = ressource introuvable
print("reponse.json() :", reponse.json())          # {} = dictionnaire vide


#Q2
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur, ou None en cas de problème."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()   # déclenche HTTPError si code 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Erreur : l'utilisateur n°{user_id} n'existe pas (code {reponse.status_code}).")
        return None
    except requests.exceptions.Timeout:
        print("Erreur : le serveur met trop de temps à répondre.")
        return None
    except requests.exceptions.ConnectionError:
        print("Erreur : impossible de joindre le serveur.")
        return None


print("\nQuestion 2 :")
print("get_user(1)   ->", get_user(1)["name"])
print("get_user(999) ->", get_user(999))


#Q3: simuler une panne réseau (adresse qui n'existe pas)
print("\nQuestion 3 :")
try:
    requests.get("https://jsonplaceholder.invalid/users", timeout=TIMEOUT)
except requests.exceptions.ConnectionError:
    print("ConnectionError interceptée : le serveur est injoignable.")


# --- Question 4 : simuler une réponse trop lente ---
# Toutes les requêtes du fichier ont timeout=TIMEOUT (2 s).
# Ici, on met volontairement un délai minuscule pour provoquer l'erreur.
# Timeout doit être intercepté AVANT ConnectionError (certaines erreurs sont les deux).
print("\nQuestion 4 :")
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
    print("La requête a répondu à temps.")
except requests.exceptions.Timeout:
    print("Timeout intercepté : le serveur a mis trop de temps à répondre.")
except requests.exceptions.ConnectionError:
    print("ConnectionError interceptée.")


#Question 5: appel_api avec nouvelles tentatives
def appel_api(url, tentatives=3):
    """
    Fait un GET sur url et renvoie le JSON, ou None après échec.
    - réessaie en cas d'erreur réseau, de délai dépassé ou de code 5xx
    - attente croissante entre les essais : 1 s, 2 s, 4 s...
    - ne réessaie PAS sur un 404 (réessayer ne changerait rien)
    """
    for essai in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)
        except requests.exceptions.Timeout:
            print(f"  Essai {essai}/{tentatives} : délai dépassé.")
        except requests.exceptions.ConnectionError:
            print(f"  Essai {essai}/{tentatives} : serveur injoignable.")
        else:
            # Pas d'exception : on regarde le code de retour
            if reponse.status_code >= 500:
                print(f"  Essai {essai}/{tentatives} : erreur serveur {reponse.status_code}.")
            elif reponse.status_code >= 400:
                print(f"  Erreur {reponse.status_code} : ressource introuvable, pas de nouvel essai.")
                return None
            else:
                return reponse.json()   # succès

        # Attente avant l'essai suivant : 1 s, puis 2 s, puis 4 s...
        if essai < tentatives:
            attente = 2 ** (essai - 1)
            print(f"  Nouvel essai dans {attente} s...")
            time.sleep(attente)

    print(f"  Échec après {tentatives} tentatives.")
    return None


print("\nQuestion 5 :")
print("Cas normal :")
print("  ->", appel_api(f"{BASE_URL}/users/1")["name"])

print("Cas 404 (pas de nouvel essai) :")
print("  ->", appel_api(f"{BASE_URL}/users/999"))

print("Cas serveur injoignable (3 essais) :")
print("  ->", appel_api("https://jsonplaceholder.invalid/users"))


# --- Tableau à compléter ---
# | Situation             | Exception ou code                   | Réaction du script                               |
# |-----------------------|-------------------------------------|--------------------------------------------------|
# | Ressource introuvable | Code 404 (HTTPError)                | Message clair, renvoie None, pas de nouvel essai |
# | Serveur injoignable   | requests.exceptions.ConnectionError | Nouveaux essais (1 s, 2 s, 4 s), puis None       |
# | Réponse trop lente    | requests.exceptions.Timeout         | Nouveaux essais (1 s, 2 s, 4 s), puis None       |
# | Erreur serveur        | Code 5xx (500, 502, 503...)         | Nouveaux essais (1 s, 2 s, 4 s), puis None       |