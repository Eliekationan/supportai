#!/bin/bash
# Démarrer le serveur Flask SupportAI

set -e

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "❌ Environnement virtuel non trouvé"
    echo "Création de l'environnement virtuel..."
    python -m venv venv
fi

# Activer l'environnement virtuel
source venv/bin/activate

# Vérifier si les dépendances sont installées
if ! pip show flask > /dev/null 2>&1; then
    echo "❌ Dépendances manquantes"
    echo "Installation des dépendances..."
    pip install -r requirements.txt
fi

# Afficher le message de démarrage
echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║           🚀 SupportAI Flask API Server               ║"
echo "║                                                        ║"
echo "║   Server disponible sur: http://localhost:5000        ║"
echo "║   Documentation API: http://localhost:5000/api/health ║"
echo "║   Appuyez sur CTRL+C pour arrêter le serveur          ║"
echo "║                                                        ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Démarrer l'application Flask
python app.py
