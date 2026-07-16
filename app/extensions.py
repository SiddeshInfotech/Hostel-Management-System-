from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Instantiate database and migration extensions
# These are instantiated without app contexts to avoid circular dependencies
db = SQLAlchemy()
migrate = Migrate()
