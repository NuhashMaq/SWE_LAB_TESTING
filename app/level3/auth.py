from __future__ import annotations

from flask import Flask
from flask_login import LoginManager

from app.level3.models import User, db

login_manager = LoginManager()
login_manager.login_view = "level3.login"  # endpoint name
# For this lab (and for VS Code's embedded browser), disable session protection
# to avoid unintended logout/redirect loops when the user agent changes.
login_manager.session_protection = None


def init_auth(app: Flask) -> None:
    login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id: str):
    try:
        return db.session.get(User, int(user_id))
    except Exception:
        return None


def ensure_default_user() -> User:
    """Create (if missing) and return a default user for the lab."""
    user = User.query.filter_by(username="admin").first()
    if user is None:
        user = User(username="admin")
        db.session.add(user)
        db.session.commit()
    return user
