from __future__ import annotations

from app.level1.services import get_home_message


def test_level1_service_message_unit():
    assert get_home_message() == "Welcome to Level 1"


def test_level1_home_route_functional(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Welcome to Level 1" in resp.data
