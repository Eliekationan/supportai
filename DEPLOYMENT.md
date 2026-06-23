# 🚀 Guide de Déploiement - SupportAI Flask API

## Déploiement Local (Développement)

### Prérequis
- Python 3.11+
- pip
- Clé API OpenAI ou Google

### Installation

```bash
# 1. Cloner le projet
cd supportai

# 2. Créer un environnement virtuel
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer les variables d'environnement
cp .env.example .env
# Éditer .env avec votre configuration
```

### Démarrage

**Windows:**
```bash
run.bat
```

**macOS/Linux:**
```bash
chmod +x run.sh
./run.sh
```

**Manual:**
```bash
python app.py
```

Le serveur démarre sur `http://localhost:5000`

---

## Déploiement avec Docker

### Prérequis
- Docker
- Docker Compose (optionnel mais recommandé)

### Avec Docker Compose (Recommandé)

```bash
# 1. Préparer le fichier .env
cp .env.example .env
# Éditer .env avec vos variables

# 2. Démarrer les conteneurs
docker-compose up -d

# 3. Vérifier le statut
docker-compose ps

# 4. Voir les logs
docker-compose logs -f supportai

# 5. Arrêter les conteneurs
docker-compose down
```

### Avec Docker seul

```bash
# 1. Builder l'image
docker build -t supportai:latest .

# 2. Lancer le conteneur
docker run -d \
  --name supportai \
  -p 5000:5000 \
  -e OPENAI_API_KEY=your_key \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  supportai:latest

# 3. Voir les logs
docker logs -f supportai

# 4. Arrêter le conteneur
docker stop supportai
docker rm supportai
```

---

## Déploiement sur Heroku

### Prérequis
- Compte Heroku
- Heroku CLI

### Étapes

```bash
# 1. Se connecter à Heroku
heroku login

# 2. Créer une nouvelle app
heroku create supportai

# 3. Ajouter les variables d'environnement
heroku config:set OPENAI_API_KEY=your_key
heroku config:set FLASK_ENV=production

# 4. Déployer le code
git push heroku main

# 5. Vérifier les logs
heroku logs --tail

# 6. Ouvrir l'app
heroku open
```

### Fichier Procfile (déjà compatible)
L'application est configurée pour utiliser gunicorn automatiquement.

---

## Déploiement sur AWS (EC2)

### Prérequis
- Instance EC2 (Ubuntu 22.04)
- Security Group autorisant HTTP/HTTPS/SSH

### Étapes

```bash
# 1. Se connecter à l'instance
ssh -i your_key.pem ubuntu@your_instance.com

# 2. Installer les dépendances système
sudo apt-get update
sudo apt-get install -y python3.11 python3-pip python3-venv nginx

# 3. Cloner le projet
git clone https://github.com/yourusername/supportai.git
cd supportai

# 4. Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate

# 5. Installer les dépendances Python
pip install -r requirements.txt

# 6. Configurer les variables d'environnement
nano .env
# Ajouter OPENAI_API_KEY, etc.

# 7. Tester l'application
python app.py

# 8. Configurer Nginx (reverse proxy)
sudo nano /etc/nginx/sites-available/supportai
```

### Configuration Nginx

```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300s;
        proxy_connect_timeout 75s;
    }
}
```

### Démarrage avec Supervisor

```bash
# 1. Installer supervisor
sudo apt-get install supervisor

# 2. Créer un fichier de configuration
sudo nano /etc/supervisor/conf.d/supportai.conf
```

```ini
[program:supportai]
directory=/home/ubuntu/supportai
command=/home/ubuntu/supportai/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 app:app
user=ubuntu
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/home/ubuntu/supportai/logs/app.log
```

```bash
# 3. Démarrer le service
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start supportai
```

### SSL avec Let's Encrypt

```bash
# 1. Installer Certbot
sudo apt-get install certbot python3-certbot-nginx

# 2. Obtenir un certificat
sudo certbot --nginx -d your_domain.com

# 3. Auto-renouvellement
sudo systemctl enable certbot.timer
```

---

## Déploiement sur Railway

### Prérequis
- Compte Railway
- GitHub repo

### Étapes

1. Aller sur https://railway.app
2. Cliquer sur "New Project"
3. Sélectionner "Deploy from GitHub"
4. Autoriser et sélectionner votre repo
5. Railway détecte automatiquement `requirements.txt` et `Procfile`
6. Ajouter les variables d'environnement via le dashboard
7. Le déploiement démarre automatiquement

---

## Déploiement sur Render

### Prérequis
- Compte Render
- GitHub repo

### Étapes

1. Aller sur https://render.com
2. Cliquer sur "New +"
3. Sélectionner "Web Service"
4. Connecter votre GitHub
5. Sélectionner le repo et la branche
6. Configuration:
   - **Name**: supportai
   - **Runtime**: Python 3.11
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free (ou payant selon vos besoins)
7. Ajouter les variables d'environnement
8. Déployer

---

## Monitoring & Logs

### Avec Docker Compose

```bash
# Logs en temps réel
docker-compose logs -f supportai

# Logs d'une période spécifique
docker-compose logs supportai --since 10m

# Vérifier la santé
docker-compose ps
```

### Avec Systemctl (Linux)

```bash
# Voir l'état
sudo systemctl status supportai

# Logs
sudo journalctl -u supportai -f

# Redémarrer
sudo systemctl restart supportai
```

---

## Mise à jour

### Avec Git

```bash
# 1. Récupérer les mises à jour
git pull origin main

# 2. Mettre à jour les dépendances
pip install -r requirements.txt

# 3. Redémarrer l'application
docker-compose restart supportai
# ou
sudo systemctl restart supportai
```

### Avec Docker

```bash
# 1. Rebuild l'image
docker build -t supportai:latest .

# 2. Redémarrer le conteneur
docker-compose down
docker-compose up -d
```

---

## Checklist de Production

- [ ] Variables d'environnement sécurisées (pas dans le repo)
- [ ] HTTPS/SSL activé
- [ ] Logging activé et monitoring
- [ ] Backups des données (`data/sessions.json`)
- [ ] Rate limiting configuré
- [ ] CORS restrictif (non `*`)
- [ ] Secrets en variables d'environnement
- [ ] Health checks configurés
- [ ] Auto-restart activé
- [ ] Monitoring & alertes setup
- [ ] Politique de rétention des logs
- [ ] Plan de disaster recovery

---

## Troubleshooting

### Port déjà en utilisation

```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS
lsof -i :5000
kill -9 <PID>
```

### Dépendances incompatibles

```bash
# Réinstaller
pip install --upgrade -r requirements.txt
```

### Permission denied

```bash
# Donner les permissions
chmod +x run.sh run.bat
```

### Erreur de base de données

```bash
# Vérifier les fichiers
ls -la data/
cat data/sessions.json
```

---

**Support**: Consultez `API_GUIDE.md` et `README.md` pour plus de détails.
