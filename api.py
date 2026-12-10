# Exercice 6 : 
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2
nb_requetes = 0  


class APIIndisponible(Exception):
    """Erreur levée quand l'API ne répond pas, même après plusieurs essais."""


def appel_api(url, tentatives=3):
    """Fait un GET sur url et renvoie le JSON. Lève APIIndisponible en cas d'échec."""
    global nb_requetes

    for essai in range(1, tentatives + 1):
        nb_requetes += 1
        try:
            reponse = requests.get(url, timeout=TIMEOUT)
        except requests.exceptions.Timeout:
            print(f"  Essai {essai}/{tentatives} : délai dépassé.")
        except requests.exceptions.ConnectionError:
            print(f"  Essai {essai}/{tentatives} : serveur injoignable.")
        else:
            if reponse.status_code >= 500:
                print(f"  Essai {essai}/{tentatives} : erreur serveur {reponse.status_code}.")
            elif reponse.status_code >= 400:
                raise APIIndisponible(f"Erreur {reponse.status_code} sur {url}")
            else:
                return reponse.json()

        if essai < tentatives:
            time.sleep(2 ** (essai - 1))   

    raise APIIndisponible(f"Impossible de joindre {url} après {tentatives} tentatives.")


def get_ressource(nom):
    """Renvoie la liste complète d'une ressource : users, posts, comments, todos ou albums."""
    return appel_api(f"{BASE_URL}/{nom}")