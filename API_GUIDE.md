# SupportAI Flask API

Une API REST pour le système de support AI basé sur LangGraph.

## Installation

### 1. Créer un environnement virtuel

```bash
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

### 3. Variables d'environnement

Créez un fichier `.env` à la racine du projet :

```env
FLASK_ENV=development
FLASK_APP=app.py
OPENAI_API_KEY=your_key_here
DATA_DIR=data
LOG_DIR=logs
```

## Utilisation

### Démarrer le serveur

```bash
python app.py
```

Le serveur démarre sur `http://localhost:5000`

## API Endpoints

### 1. Health Check
```
GET /api/health
```
Vérifie que le serveur est actif.

**Réponse (200):**
```json
{
  "status": "ok",
  "timestamp": "2024-01-15T10:30:00.000000"
}
```

### 2. Envoyer un message
```
POST /api/chat
```

**Body:**
```json
{
  "message": "Comment puis-je créer un ticket?",
  "session_id": "uuid-optionnel",
  "stream": false
}
```

**Réponse (200):**
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "user_message": "Comment puis-je créer un ticket?",
  "bot_response": "Pour créer un ticket...",
  "timestamp": "2024-01-15T10:30:00.000000"
}
```

### 3. Récupérer l'historique
```
GET /api/chat/<session_id>
```

**Réponse (200):**
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "messages": [
    {
      "role": "user",
      "content": "Comment puis-je créer un ticket?",
      "timestamp": "2024-01-15T10:30:00.000000"
    },
    {
      "role": "bot",
      "content": "Pour créer un ticket...",
      "timestamp": "2024-01-15T10:30:01.000000"
    }
  ],
  "created_at": "2024-01-15T10:30:00.000000",
  "updated_at": "2024-01-15T10:30:01.000000"
}
```

### 4. Lister toutes les sessions
```
GET /api/sessions
```

**Réponse (200):**
```json
{
  "sessions": [
    {
      "session_id": "550e8400-e29b-41d4-a716-446655440000",
      "created_at": "2024-01-15T10:30:00.000000",
      "updated_at": "2024-01-15T10:30:01.000000",
      "message_count": 2
    }
  ]
}
```

### 5. Supprimer une session
```
DELETE /api/chat/<session_id>
```

**Réponse (200):**
```json
{
  "message": "Session supprimée",
  "session_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

## Streaming

Pour recevoir les réponses en streaming (Server-Sent Events), définissez `"stream": true` dans le body du POST:

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour", "stream": true}' \
  --compressed
```

## Structure du projet

```
supportai/
├── app.py                 # Application Flask principale
├── config.py              # Configuration
├── database.py            # Gestion de la base de données
├── requirements.txt       # Dépendances Python
├── graph/                 # Graphe LangGraph
│   ├── workflow.py
│   ├── state.py
│   └── routes.py
├── agents/                # Agents IA
│   ├── supervisor.py
│   ├── ticket_agent.py
│   └── rag_agent.py
├── llms/                  # Configuration LLM
├── utils.py               # Utilitaires
└── data/                  # Données persistantes (créé automatiquement)
    └── sessions.json      # Historique des conversations
```

## Tests

### Tester avec cURL

```bash
# Health check
curl http://localhost:5000/api/health

# Envoyer un message
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Bonjour!",
    "stream": false
  }'

# Récupérer l'historique
curl http://localhost:5000/api/chat/<session_id>

# Lister les sessions
curl http://localhost:5000/api/sessions

# Supprimer une session
curl -X DELETE http://localhost:5000/api/chat/<session_id>
```

### Tester avec Python

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

# Envoyer un message
response = requests.post(f"{BASE_URL}/chat", json={
    "message": "Bonjour!",
    "stream": False
})

result = response.json()
print(f"Session: {result['session_id']}")
print(f"Bot: {result['bot_response']}")

# Récupérer l'historique
session_id = result['session_id']
history = requests.get(f"{BASE_URL}/chat/{session_id}").json()
print(json.dumps(history, indent=2))
```

## Performance

- Les réponses sont sauvegardées en JSON pour une persistance simple
- Pour une production avec beaucoup d'utilisateurs, considérez une base de données (PostgreSQL, MongoDB)
- Le streaming permet une meilleure UX avec les réponses longues

## Améliorations futures

- [ ] Intégration PostgreSQL/MongoDB pour la persistance
- [ ] Authentification & autorisation (JWT)
- [ ] Rate limiting
- [ ] Logging avancé
- [ ] Caching des réponses
- [ ] Documentation Swagger/OpenAPI
- [ ] Tests unitaires et d'intégration
- [ ] Docker support
