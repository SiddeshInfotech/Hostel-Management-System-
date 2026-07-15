from flask import Flask
from config import config_by_name

def create_app(config_name='development'):
    """Application factory to instantiate the Flask app."""
    app = Flask(__name__)
    
    # Load configuration
    config_obj = config_by_name.get(config_name, config_by_name['default'])
    app.config.from_object(config_obj)
    
    # Simple root route for health-checking/verification
    @app.route('/')
    def index():
        return {
            "status": "success",
            "message": "Hostel Management System Backend is running!"
        }
        
    return app
