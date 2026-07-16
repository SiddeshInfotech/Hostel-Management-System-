import os
from datetime import timedelta
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

class Config:
    """Base Configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-fallback-secret-key')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # MySQL Database credentials fetched from environment
    DB_USERNAME = os.environ.get('DB_USERNAME', os.environ.get('DB_USER', 'root'))
    DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
    DB_HOST = os.environ.get('DB_HOST', 'localhost')
    DB_PORT = os.environ.get('DB_PORT', '3306')
    DB_NAME = os.environ.get('DB_NAME', 'hostel_management')
    
    # URL-encoded credentials to handle special characters (like '@' in password)
    DB_USERNAME_ESC = quote_plus(DB_USERNAME)
    DB_PASSWORD_ESC = quote_plus(DB_PASSWORD)
    
    # Example token expiration setting
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)

class DevelopmentConfig(Config):
    """Development stage configuration."""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{Config.DB_USERNAME_ESC}:{Config.DB_PASSWORD_ESC}@{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}"

class TestingConfig(Config):
    """Testing stage configuration."""
    TESTING = True
    DEBUG = True
    # Append '_test' for test database to isolate development database
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{Config.DB_USERNAME_ESC}:{Config.DB_PASSWORD_ESC}@{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}_test"

class ProductionConfig(Config):
    """Production stage configuration."""
    DEBUG = False
    # In production, we construct from same credentials, or can be overridden via DATABASE_URL
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 
        f"mysql+pymysql://{Config.DB_USERNAME_ESC}:{Config.DB_PASSWORD_ESC}@{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}"
    )

# Configuration dictionary map
config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
