from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import asyncio
import json
from datetime import datetime
import uuid
from functools import wraps

from langchain_core.messages import HumanMessage
from graph.workflow import graph
from utils import extract_text
from database import Database

app = Flask(__name__)
CORS(app)

db = Database()

def async_handler(f):
    """Décorateur pour gérer les fonctions async dans Flask"""
    @wraps(f)
    def wrapper(*args, **kwargs):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(f(*args, **kwargs))
        finally:
            loop.close()
    return wrapper

@app.route('/api/health', methods=['GET'])
def health():
    """Endpoint de vérification de santé"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.utcnow().isoformat()
    }), 200

@app.route('/api/chat', methods=['POST'])
@async_handler
async def chat():
    """
    Endpoint pour envoyer un message et obtenir une réponse
    
    Body JSON:
    {
        "message": "Votre question",
        "session_id": "uuid-optionnel" (créé automatiquement si absent),
        "stream": false (pour streaming des réponses)
    }
    """
    data = request.get_json()
    # print("data", data)
    if not data or 'message' not in data:
        return jsonify({'error': 'Champ "message" requis'}), 400

    if not data or 'user' not in data:
        return jsonify({'error': 'Champ "utilisateur" requis'}), 400
    
    message = data.get('message')
    user = data.get('user')
    
    config = {
        "configurable": {
            "thread_id": user.get('id', 'user_1')
        }
    }
    
    response = await graph.ainvoke(
        {
            "messages": [HumanMessage(content=message)],
             "user": user
        },
        config=config
    )
    
    last_message = response["messages"][-1]
    bot_response = extract_text(last_message)
    
    # db.save_message(session_id, 'bot', bot_response)
    
    return jsonify({
        # 'session_id': session_id,
        'user_message': message,
        'bot_response': bot_response,
        'timestamp': datetime.utcnow().isoformat()
    }), 200
    # try:
        
    # except Exception as e:
    #     return jsonify({'error': str(e)}), 500

@app.route('/api/chat/<session_id>', methods=['GET'])
def get_chat_history(session_id):
    """Récupère l'historique de conversation d'une session"""
    try:
        history = db.get_conversation_history(session_id)
        
        if not history:
            return jsonify({'error': 'Session non trouvée'}), 404
        
        return jsonify({
            'session_id': session_id,
            'messages': history
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat/<session_id>', methods=['DELETE'])
def delete_session(session_id):
    """Supprime une session de conversation"""
    try:
        db.delete_session(session_id)
        return jsonify({
            'message': 'Session supprimée',
            'session_id': session_id
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sessions', methods=['GET'])
def list_sessions():
    """Liste toutes les sessions actives"""
    try:
        sessions = db.list_all_sessions()
        return jsonify({'sessions': sessions}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

async def stream_response(message, session_id, config):
    """Génère une réponse en streaming (Server-Sent Events)"""
    try:
        response = await graph.ainvoke(
            {
                "messages": [HumanMessage(content=message)]
            },
            config=config
        )
        
        last_message = response["messages"][-1]
        bot_response = extract_text(last_message)
        
        db.save_message(session_id, 'bot', bot_response)
        
        for i, char in enumerate(bot_response):
            chunk = {
                'type': 'chunk',
                'data': char,
                'position': i,
                'total': len(bot_response)
            }
            yield f"data: {json.dumps(chunk)}\n\n"
            await asyncio.sleep(0.01)
        
        yield f"data: {json.dumps({'type': 'end', 'session_id': session_id})}\n\n"
        
    except Exception as e:
        yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint non trouvé'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Erreur serveur interne'}), 500

if __name__ == '__main__':
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )
