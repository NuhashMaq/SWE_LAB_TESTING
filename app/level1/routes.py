from __future__ import annotations

from flask import Blueprint, render_template

from app.level1.services import get_home_message

level1_bp = Blueprint("level1", __name__, template_folder="templates")


@level1_bp.get("/")
def home():
    return render_template("home.html", message=get_home_message())
