import json
import os
from datetime import datetime
from pathlib import Path

class Database:
    """Gestionnaire de base de données simple basé sur JSON"""
    
    def __init__(self, data_dir='data'):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.sessions_file = self.data_dir / 'sessions.json'
        self._ensure_sessions_file()
    
    def _ensure_sessions_file(self):
        """Crée le fichier sessions.json s'il n'existe pas"""
        if not self.sessions_file.exists():
            self.sessions_file.write_text(json.dumps({}, indent=2))
    
    def _load_sessions(self):
        """Charge toutes les sessions du fichier"""
        try:
            content = self.sessions_file.read_text()
            return json.loads(content)
        except:
            return {}
    
    def _save_sessions(self, sessions):
        """Sauvegarde toutes les sessions dans le fichier"""
        self.sessions_file.write_text(json.dumps(sessions, indent=2))
    
    def save_message(self, session_id, role, content):
        """Sauvegarde un message dans la session"""
        sessions = self._load_sessions()
        
        if session_id not in sessions:
            sessions[session_id] = {
                'created_at': datetime.utcnow().isoformat(),
                'messages': []
            }
        
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        sessions[session_id]['messages'].append(message)
        sessions[session_id]['updated_at'] = datetime.utcnow().isoformat()
        
        self._save_sessions(sessions)
    
    def get_conversation_history(self, session_id):
        """Récupère l'historique complet d'une session"""
        sessions = self._load_sessions()
        
        if session_id not in sessions:
            return None
        
        return sessions[session_id]
    
    def delete_session(self, session_id):
        """Supprime une session"""
        sessions = self._load_sessions()
        
        if session_id in sessions:
            del sessions[session_id]
            self._save_sessions(sessions)
    
    def list_all_sessions(self):
        """Liste tous les IDs de sessions avec métadonnées"""
        sessions = self._load_sessions()
        
        return [
            {
                'session_id': sid,
                'created_at': session.get('created_at'),
                'updated_at': session.get('updated_at'),
                'message_count': len(session.get('messages', []))
            }
            for sid, session in sessions.items()
        ]
    
    def clear_old_sessions(self, days=30):
        """Supprime les sessions inactives depuis plus de N jours"""
        from datetime import timedelta
        
        sessions = self._load_sessions()
        cutoff = datetime.utcnow() - timedelta(days=days)
        
        to_delete = []
        for sid, session in sessions.items():
            updated = datetime.fromisoformat(session.get('updated_at', session.get('created_at')))
            if updated < cutoff:
                to_delete.append(sid)
        
        for sid in to_delete:
            del sessions[sid]
        
        if to_delete:
            self._save_sessions(sessions)
        
        return to_delete
