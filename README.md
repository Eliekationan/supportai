# 🚀 SupportAI - API Flask

Transformation d'un projet LangGraph en application Flask pour exposer des APIs REST.

## ✨ Nouvelles Features

✅ **API REST complète** - Endpoints pour envoyer des messages et gérer les sessions  
✅ **Streaming Server-Sent Events** - Réponses en temps réel avec SSE  
✅ **Persistance JSON** - Historique des conversations sauvegardé  
✅ **CORS activé** - Prêt pour les requêtes front-end  
✅ **Gestion des sessions** - Support des conversations multi-messages  
✅ **Documentation complète** - Guide d'utilisation inclus  

## 🛠️ Configuration rapide

### 1. Cloner et préparer l'environnement

```bash
cd supportai
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer les variables d'environnement

```bash
# Copier le fichier exemple
cp .env.example .env

# Éditer .env et ajouter votre clé OpenAI
# OPENAI_API_KEY=sk-...
```

### 4. Démarrer le serveur

```bash
python app.py
```

Le serveur sera accessible sur `http://localhost:5000`

## 📡 Endpoints API

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/health` | Vérifier l'état du serveur |
| POST | `/api/chat` | Envoyer un message |
| GET | `/api/chat/<session_id>` | Récupérer l'historique |
| DELETE | `/api/chat/<session_id>` | Supprimer une session |
| GET | `/api/sessions` | Lister toutes les sessions |

## 💬 Exemples d'utilisation

### Avec cURL

```bash
# Health check
curl http://localhost:5000/api/health

# Envoyer un message
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour!"}'

# Avec streaming
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour!", "stream": true}'
```

### Avec Python

```python
import requests

response = requests.post('http://localhost:5000/api/chat', json={
    'message': 'Bonjour!',
    'stream': False
})

result = response.json()
print(f"Session: {result['session_id']}")
print(f"Bot: {result['bot_response']}")
```

### Avec JavaScript/Fetch

```javascript
const response = await fetch('http://localhost:5000/api/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message: 'Bonjour!' })
});

const data = await response.json();
console.log(data.bot_response);
```

## 🧪 Tests

### Utiliser le script de test fourni

```bash
# Terminal 1: Démarrer le serveur
python app.py

# Terminal 2: Lancer les tests
python test_api.py
```

## 📁 Structure du projet

```
supportai/
├── app.py                 # Application Flask principale
├── config.py              # Configuration (dev, test, prod)
├── database.py            # Gestion persistance (JSON)
├── test_api.py            # Tests API avec client
├── requirements.txt       # Dépendances Python
├── .env.example           # Variables d'environnement (template)
├── API_GUIDE.md           # Documentation API détaillée
├── graph/                 # Workflow LangGraph
│   ├── workflow.py
│   ├── state.py
│   └── routes.py
├── agents/                # Agents IA
│   ├── supervisor.py
│   ├── ticket_agent.py
│   └── rag_agent.py
├── llms/                  # Configuration LLM
├── mcp_client/            # Client MCP
├── utils.py               # Utilitaires
└── data/                  # Données (créé automatiquement)
    └── sessions.json      # Historique conversations
```

## 🔧 Fichiers modifiés/créés

### Fichiers créés
- `app.py` - Application Flask avec tous les endpoints
- `database.py` - Gestionnaire de persistance JSON
- `config.py` - Configuration Flask (dev/test/prod)
- `test_api.py` - Script de test client
- `requirements.txt` - Mise à jour des dépendances
- `.env.example` - Template de configuration
- `.gitignore` - Exclusions Git
- `API_GUIDE.md` - Documentation API
- `README.md` - Ce fichier

### Fichiers originaux conservés
- Tous les fichiers du projet original (agents, graph, llms, etc.)

## 🚀 Déploiement

### Avec Gunicorn (production)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Avec Docker (optionnel)

Créez un `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Puis:
```bash
docker build -t supportai .
docker run -p 5000:5000 supportai
```

## 📝 Logging

Les logs sont sauvegardés dans le dossier `logs/`. Les réponses et sessions sont persistées dans `data/sessions.json`.

## 🔐 Sécurité - À faire

Pour la production, à ajouter:
- [ ] Authentification JWT
- [ ] Rate limiting
- [ ] HTTPS/SSL
- [ ] Validation stricte des inputs
- [ ] Logging avancé
- [ ] Base de données (PostgreSQL, MongoDB)
- [ ] Tests unitaires

## 🛑 Troubleshooting

### Port 5000 déjà en utilisation
```bash
# Utiliser un autre port
python app.py --port 8000
```

### Erreur de clé API OpenAI
```bash
# Vérifier le fichier .env
cat .env
# Ajouter ou mettre à jour la clé
export OPENAI_API_KEY=sk-...
```

### Dépendances incompatibles
```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

## 📚 Documentation complète

Voir `API_GUIDE.md` pour la documentation détaillée de tous les endpoints.

## 🤝 Contribution

Pour ajouter des features:
1. Créez une branche: `git checkout -b feature/ma-feature`
2. Commitez vos changements: `git commit -m "Add feature"`
3. Poussez: `git push origin feature/ma-feature`

## 📄 Licence

Tous les droits réservés.

---

**Créé avec ❤️ par Copilot**
