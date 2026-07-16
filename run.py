import sys
try:
    import tomllib
except ModuleNotFoundError:
    try:
        import tomli as tomllib
        sys.modules['tomllib'] = tomllib
    except ModuleNotFoundError:
        pass

import os
from app import create_app

# Fetch configuration stage from environment, default to development
config_name = os.getenv('FLASK_ENV', 'development')
app = create_app(config_name)

if __name__ == '__main__':
    # Run the application
    app.run(host='127.0.0.1', port=5000)
