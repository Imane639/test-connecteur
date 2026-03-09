<<<<<<< HEAD
# API de Test - Guide d'utilisation

## 📋 Description

Une API RESTful simple avec Flask pour gérer des utilisateurs. Elle comprend des opérations CRUD (Créer, Lire, Mettre à jour, Supprimer).

## � Configuration de l'environnement virtuel

### 1. Créer un environnement virtuel

```bash
python -m venv venv
```

### 2. Activer l'environnement virtuel

**Sur Windows :**
```bash
venv\Scripts\activate
```

**Sur Mac/Linux :**
```bash
source venv/bin/activate
```

Vous verrez `(venv)` au début de votre terminal si c'est activé ✅

## 🚀 Démarrage rapide

### 1. Installer les dépendances

Avec l'environnement virtuel activé :

```bash
pip install flask
```

### 2. Créer un fichier requirements.txt

```bash
pip freeze > requirements.txt
```

### 2. Lancer l'API

```bash
python api.py
```

L'API sera disponible sur : `http://localhost:5000`

## 📡 Endpoints disponibles

| Méthode | Endpoint | Description |
|---------|----------|------------|
| GET | `/` | Message d'accueil |
| GET | `/users` | Récupérer tous les utilisateurs |
| GET | `/users/<id>` | Récupérer un utilisateur par ID |
| POST | `/users` | Créer un nouvel utilisateur |
| PUT | `/users/<id>` | Mettre à jour un utilisateur |
| DELETE | `/users/<id>` | Supprimer un utilisateur |

## 🧪 Tester l'API

### Option 1 : Avec VS Code REST Client (Recommandé)

1. **Installez l'extension** : Cherchez "REST Client" par Huachao Mao dans les extensions VS Code
2. **Ouvrez** `api.http`
3. **Cliquez sur** "Send Request" au-dessus de chaque test

### Option 2 : Avec Postman mais accède uniquement aux urls publiques( versio desktop accède au localhost)

1. Créez une nouvelle collection
2. Testez chaque endpoint en suivant les exemples dans `api.http`

### Option 3 : Avec curl (Ligne de commande)

```bash
# GET tous les utilisateurs (on peut ajouter un -i pour savoir le code d'erreur)
curl http://localhost:5000/users 

# GET un utilisateur spécifique
curl http://localhost:5000/users/1

# POST - Créer un utilisateur ( le x pour spécifier la requete car curl fait par défaut un get, H pour spécifier le type et d c'est le corps de la data)
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \   
  -d "{\"name\": \"Eve\", \"email\": \"eve@example.com\"}"

# PUT - Mettre à jour
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"Alice Updated\"}"

# DELETE - Supprimer
curl -X DELETE http://localhost:5000/users/1
```

## 📝 Exemples de réponses

### Succès (200)
```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com"
}
```

### Erreur (404)
```json
{
  "error": "Utilisateur non trouvé"
}
```

### Erreur de validation (400)
```json
{
  "error": "Les champs 'name' et 'email' sont requis"
}
```

## 💡 Notes

- L'API utilise une liste en mémoire (données perdues au redémarrage)
- Pour une application en production, utilisez une base de données
- Le serveur s'arrête automatiquement quand vous fermez le terminal
- Pour désactiver l'environnement virtuel : `deactivate`
- Pour réinstaller les dépendances depuis requirements.txt : `pip install -r requirements.txt`
- Prochaine étape : écrire le résultat de ton API dans un fichier.
=======
# test-connecteur
API locale (api.py) → connecteur.py → resultat.json → GitHub 

