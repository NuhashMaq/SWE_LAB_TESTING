from __future__ import annotations

from app.level2.services import submit_contact


def test_level2_service_submit_contact_unit():
    msg = submit_contact("Alice", "alice@example.com", "Hello")
    assert "Thanks Alice" in msg


def test_level2_contact_get_functional(client):
    resp = client.get("/level2/contact")
    assert resp.status_code == 200
    assert b"Contact (Level 2)" in resp.data
    # (optional) demonstrates reuse from level1
    assert b"Welcome to Level 1" in resp.data


def test_level2_contact_post_invalid_functional(client):
    resp = client.post(
        "/level2/contact",
        data={"name": "", "email": "bad", "message": ""},
    )
    assert resp.status_code == 200
    assert b"This field is required" in resp.data or b"Invalid email address" in resp.data


def test_level2_contact_post_valid_functional(client):
    resp = client.post(
        "/level2/contact",
        data={"name": "Alice", "email": "alice@example.com", "message": "Hello there!"},
    )
    assert resp.status_code == 200
    assert b"We received your message" in resp.data
