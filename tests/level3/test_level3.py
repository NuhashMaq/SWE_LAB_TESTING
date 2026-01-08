from __future__ import annotations


def test_level3_dashboard_redirects_when_not_logged_in(client):
    """Protected route should redirect to login."""
    response = client.get("/level3/dashboard")
    assert response.status_code in (301, 302)
    assert "/level3/login" in response.headers.get("Location", "")


def test_level3_login_opens_dashboard(client):
    """Login endpoint should let us access dashboard."""
    response = client.get("/level3/login", follow_redirects=True)
    assert response.status_code == 200
    assert b"Dashboard (Level 3)" in response.data


def test_level3_notes_api_create_and_list(logged_in_client):
    """Basic CRUD API test: create one note, then confirm it appears in the list."""
    created = logged_in_client.post(
        "/level3/notes",
        json={"title": "Hello", "body": "World"},
    )
    assert created.status_code == 201
    note_id = created.get_json()["id"]

    listing = logged_in_client.get("/level3/notes")
    assert listing.status_code == 200
    notes = listing.get_json()
    assert any(n["id"] == note_id for n in notes)
