@echo off
REM Démarrer le serveur Flask SupportAI

setlocal enabledelayedexpansion

REM Vérifier si l'environnement virtuel existe
if not exist "venv" (
    echo ❌ Environnement virtuel non trouvé
    echo Création de l'environnement virtuel...
    python -m venv venv
)

REM Activer l'environnement virtuel
call venv\Scripts\activate.bat

REM Vérifier si les dépendances sont installées
pip show flask >nul 2>&1
if errorlevel 1 (
    echo ❌ Dépendances manquantes
    echo Installation des dépendances...
    pip install -r requirements.txt
)

REM Afficher le message de démarrage
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║           🚀 SupportAI Flask API Server               ║
echo ║                                                        ║
echo ║   Server disponible sur: http://localhost:5000        ║
echo ║   Documentation API: http://localhost:5000/api/health ║
echo ║   Appuyez sur CTRL+C pour arrêter le serveur          ║
echo ║                                                        ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Démarrer l'application Flask
python app.py

endlocal
