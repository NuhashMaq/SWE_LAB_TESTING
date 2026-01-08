from __future__ import annotations

from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user

from app.level1.services import get_home_message  # Level 3 reuses Level 1
from app.level2.services import submit_contact  # Level 3 reuses Level 2
from app.level3.auth import ensure_default_user
from app.level3.services import (
    create_note,
    delete_note,
    get_note,
    list_notes,
    update_note,
)

level3_bp = Blueprint(
    "level3",
    __name__,
    url_prefix="/level3",
    template_folder="templates",
)


def _dashboard_context() -> dict:
    # Demonstrate reuse from lower levels.
    sample = submit_contact("Admin", "admin@example.com", "Hello")
    return {
        "home_message": get_home_message(),
        "sample_confirmation": sample,
    }


@level3_bp.get("/login")
def login():
    user = ensure_default_user()
    login_user(user)

    # VS Code's embedded browser sometimes does not persist cookies across redirects,
    # which can cause an infinite login<->dashboard redirect loop that appears as a
    # blank/white page. If we detect VS Code-specific query parameters, render the
    # dashboard directly after logging in.
    if request.args.get("vscodeBrowserReqId") or request.args.get("id"):
        return render_template("dashboard.html", **_dashboard_context())

    # If Flask-Login redirected here, it will provide ?next=/some/path.
    # Only allow relative paths to avoid open redirects.
    next_url = request.args.get("next")
    if next_url and next_url.startswith("/"):
        return redirect(next_url)
    return redirect(url_for("level3.dashboard"))


@level3_bp.get("/logout")
def logout():
    logout_user()
    return redirect(url_for("level1.home"))


@level3_bp.get("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", **_dashboard_context())


# --- CRUD API for Notes (JSON) ---


@level3_bp.get("/notes")
@login_required
def notes_list():
    notes = list_notes()
    return jsonify([
        {"id": n.id, "title": n.title, "body": n.body}
        for n in notes
    ])


@level3_bp.post("/notes")
@login_required
def notes_create():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    body = (data.get("body") or "").strip()

    if not title or not body:
        return jsonify({"error": "title and body are required"}), 400

    note = create_note(title=title, body=body)
    return jsonify({"id": note.id, "title": note.title, "body": note.body}), 201


@level3_bp.get("/notes/<int:note_id>")
@login_required
def notes_get(note_id: int):
    note = get_note(note_id)
    if note is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"id": note.id, "title": note.title, "body": note.body})


@level3_bp.put("/notes/<int:note_id>")
@login_required
def notes_update(note_id: int):
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    body = (data.get("body") or "").strip()

    if not title or not body:
        return jsonify({"error": "title and body are required"}), 400

    note = update_note(note_id, title=title, body=body)
    if note is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"id": note.id, "title": note.title, "body": note.body})


@level3_bp.delete("/notes/<int:note_id>")
@login_required
def notes_delete(note_id: int):
    ok = delete_note(note_id)
    if not ok:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": True})
