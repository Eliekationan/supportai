"""
Script de test pour les API Flask
"""

import requests
import json
import time
from typing import Optional

BASE_URL = "http://localhost:5000/api"

class APIClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
    
    def health_check(self) -> dict:
        """Vérifie l'état du serveur"""
        response = requests.get(f"{self.base_url}/health")
        response.raise_for_status()
        return response.json()
    
    def send_message(self, message: str, session_id: Optional[str] = None, stream: bool = False) -> dict:
        """Envoie un message"""
        payload = {
            "message": message,
            "stream": stream
        }
        if session_id:
            payload["session_id"] = session_id
        
        response = requests.post(f"{self.base_url}/chat", json=payload)
        response.raise_for_status()
        return response.json()
    
    def get_history(self, session_id: str) -> dict:
        """Récupère l'historique d'une session"""
        response = requests.get(f"{self.base_url}/chat/{session_id}")
        response.raise_for_status()
        return response.json()
    
    def list_sessions(self) -> dict:
        """Liste toutes les sessions"""
        response = requests.get(f"{self.base_url}/sessions")
        response.raise_for_status()
        return response.json()
    
    def delete_session(self, session_id: str) -> dict:
        """Supprime une session"""
        response = requests.delete(f"{self.base_url}/chat/{session_id}")
        response.raise_for_status()
        return response.json()
    
    def stream_message(self, message: str, session_id: Optional[str] = None):
        """Envoie un message avec streaming"""
        payload = {
            "message": message,
            "stream": True
        }
        if session_id:
            payload["session_id"] = session_id
        
        response = requests.post(
            f"{self.base_url}/chat",
            json=payload,
            stream=True
        )
        response.raise_for_status()
        
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode('utf-8').replace('data: ', ''))
                yield data

def main():
    client = APIClient()
    
    print("🚀 Test de l'API SupportAI\n")
    
    # Test 1: Health Check
    print("1️⃣  Health Check...")
    try:
        health = client.health_check()
        print(f"✅ Serveur OK: {health['status']}")
        print(f"   Timestamp: {health['timestamp']}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
        return
    
    # Test 2: Envoyer un message
    print("2️⃣  Envoyer un message...")
    try:
        result = client.send_message("Bonjour! Peux-tu m'aider?")
        session_id = result['session_id']
        print(f"✅ Message envoyé")
        print(f"   Session ID: {session_id}")
        print(f"   Bot: {result['bot_response'][:100]}...\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
        return
    
    # Test 3: Envoyer un second message dans la même session
    print("3️⃣  Envoyer un autre message...")
    try:
        result = client.send_message(
            "Comment créer un ticket?",
            session_id=session_id
        )
        print(f"✅ Message envoyé")
        print(f"   Bot: {result['bot_response'][:100]}...\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 4: Récupérer l'historique
    print("4️⃣  Récupérer l'historique...")
    try:
        history = client.get_history(session_id)
        print(f"✅ Historique récupéré")
        print(f"   Messages: {len(history['messages'])}")
        print(f"   Créé: {history['created_at']}")
        print(f"   Mis à jour: {history['updated_at']}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 5: Lister les sessions
    print("5️⃣  Lister les sessions...")
    try:
        sessions = client.list_sessions()
        print(f"✅ Sessions récupérées: {len(sessions['sessions'])}")
        for session in sessions['sessions'][:3]:
            print(f"   - {session['session_id']}: {session['message_count']} messages\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 6: Streaming (optionnel)
    print("6️⃣  Test streaming...")
    try:
        print("   Réponse en streaming: ", end="", flush=True)
        for chunk in client.stream_message("Donne-moi une réponse courte"):
            if chunk.get('type') == 'chunk':
                print(chunk.get('data', ''), end="", flush=True)
            elif chunk.get('type') == 'end':
                print("\n✅ Streaming terminé\n")
                break
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 7: Supprimer une session
    print("7️⃣  Supprimer une session...")
    try:
        result = client.delete_session(session_id)
        print(f"✅ Session supprimée: {result['message']}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    print("✨ Tous les tests terminés!")

if __name__ == "__main__":
    main()
