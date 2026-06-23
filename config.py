import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration de base"""
    DEBUG = False
    TESTING = False
    JSON_SORT_KEYS = False
    
    # Flask-CORS
    CORS_ORIGINS = "*"
    
    # Chemins
    DATA_DIR = os.getenv('DATA_DIR', 'data')
    LOG_DIR = os.getenv('LOG_DIR', 'logs')

class DevelopmentConfig(Config):
    """Configuration de développement"""
    DEBUG = True
    TESTING = False

class TestingConfig(Config):
    """Configuration de test"""
    DEBUG = True
    TESTING = True
    DATA_DIR = 'test_data'

class ProductionConfig(Config):
    """Configuration de production"""
    DEBUG = False
    TESTING = False

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

def get_config(env=None):
    """Récupère la configuration basée sur l'environnement"""
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
