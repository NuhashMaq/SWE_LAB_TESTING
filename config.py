from __future__ import annotations

import os


class Config:
    """Base configuration.

    Note: CSRF is disabled by default here to keep lab tests simple.
    In real apps, enable CSRF.
    """

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///incremental_multi_level_testing.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = False
