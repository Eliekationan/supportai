#!/usr/bin/env python
"""Quick test to verify Flask app and database initialization"""

from app import app
from database import Database

print('✅ App et Database importés')

db = Database()
print('✅ Base de données initialisée')

print('\n📊 Résumé:')
routes = [r for r in app.url_map.iter_rules() if "api" in str(r)]
print(f'- Routes Flask: {len(routes)} endpoints')
print(f'- Sessions actuelles: {len(db.list_all_sessions())}')

print('\n🚀 L\'application est prête à démarrer!')
print('   Commande: python app.py')
print('   Puis accédez à: http://localhost:5000/api/health')
