from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

from backend.config import get_config

db = SQLAlchemy()


def create_app():
    """Application factory for SympTrack backend."""
    app = Flask(__name__)
    app_config = get_config()
    app.config.from_object(app_config)

    # Extensions
    db.init_app(app)
    CORS(app, resources={r"/*": {"origins": app_config.CORS_ORIGINS}})

    # Register blueprints
    from .auth.routes import auth_bp
    from .routes.symptoms import symptoms_bp
    from .routes.dashboard import dashboard_bp
    from .routes.admin import admin_bp
    from .routes.chatbot import chatbot_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(symptoms_bp, url_prefix="/symptoms")
    app.register_blueprint(dashboard_bp, url_prefix="/dashboard")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(chatbot_bp, url_prefix="/chatbot")

    # CLI command placeholder for DB initialization
    @app.cli.command("init-db")
    def init_db_command():
        """Initialize the database tables."""
        from .models import user, symptoms, chatlog  # noqa: F401

        with app.app_context():
            db.create_all()
        print("Database initialized.")

    return app

