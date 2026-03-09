import requests
import json

# 1. Appeler l'API (en stage ce sera l'API de l'outil IA)
response = requests.get("http://localhost:5000/users")
data = response.json()

# 2. Sauvegarder le résultat dans un fichier
with open("resultat.json", "w") as f:
    json.dump(data, f, indent=2)

print("Fichier créé !")