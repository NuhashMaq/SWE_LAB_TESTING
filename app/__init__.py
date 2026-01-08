from __future__ import annotations

from flask import Flask

from config import Config


def create_app(config_object: type[Config] | None = None) -> Flask:
    """Flask application factory.

    - Registers blueprints for Level 1/2/3.
    - Initializes DB + authentication.
    """

    app = Flask(__name__)
    app.config.from_object(config_object or Config)

    from app.level3.models import db
    from app.level3.auth import init_auth

    db.init_app(app)
    init_auth(app)

    from app.level1.routes import level1_bp
    from app.level2.routes import level2_bp
    from app.level3.routes import level3_bp

    app.register_blueprint(level1_bp)
    app.register_blueprint(level2_bp)
    app.register_blueprint(level3_bp)

    with app.app_context():
        db.create_all()

    return app
