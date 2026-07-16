import sys
try:
    import tomllib
except ModuleNotFoundError:
    try:
        import tomli as tomllib
        sys.modules['tomllib'] = tomllib
    except ModuleNotFoundError:
        pass

import asyncio
# Compatibility patch for early Python 3.11 pre-releases (like 3.11.0a3) that lack asyncio.Runner
if not hasattr(asyncio, 'Runner'):
    class Runner:
        def __init__(self, *args, **kwargs):
            self._loop = None
        def __enter__(self):
            self._lazy_init()
            return self
        def __exit__(self, exc_type, exc_val, exc_tb):
            self.close()
        def close(self):
            if self._loop:
                try:
                    self._loop.run_until_complete(self._loop.shutdown_asyncgens())
                finally:
                    self._loop.close()
                    self._loop = False
        def get_loop(self):
            self._lazy_init()
            return self._loop
        def run(self, coro):
            self._lazy_init()
            return self._loop.run_until_complete(coro)
        def _lazy_init(self):
            if self._loop is False:
                raise RuntimeError("Runner is closed")
            if self._loop is None:
                self._loop = asyncio.new_event_loop()
    asyncio.Runner = Runner

from flask import Flask, jsonify
from app.config import config_by_name
from app.extensions import db, migrate
from app.routes import student_bp, room_bp, allocation_bp, fee_bp, complaint_bp, visitor_bp, admin_bp

def create_app(config_name: str = 'development') -> Flask:
    """
    Application Factory pattern to create and configure the Flask app.
    
    :param config_name: The configuration environment name ('development', 'testing', 'production')
    :return: An initialized Flask application instance
    """
    # Create the Flask application instance
    app = Flask(__name__)
    
    # Load configuration settings
    app.config.from_object(config_by_name.get(config_name, config_by_name['default']))
    
    # Initialize the database extension
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Register blueprints
    app.register_blueprint(student_bp)
    app.register_blueprint(room_bp)
    app.register_blueprint(allocation_bp)
    app.register_blueprint(fee_bp)
    app.register_blueprint(complaint_bp)
    app.register_blueprint(visitor_bp)
    app.register_blueprint(admin_bp)
    
    # Base/Check route to verify the server is running correctly
    @app.route('/')
    def index():
        return jsonify({
            "status": "success",
            "message": "Welcome to Hostel Management System API!",
            "version": "1.0.0"
        }), 200
        
    return app
