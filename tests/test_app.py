import pytest

import app as lab


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """Use an isolated temporary SQLite database for every test."""
    monkeypatch.setattr(lab, "DB", tmp_path / "test-lab.db")
    lab.app.config.update(TESTING=True, SECRET_KEY="test-only-secret")
    lab.init_db()
    return lab.app.test_client()


def login(client, username="alice", password="alice123"):
    return client.post("/login", data={"username": username, "password": password}, follow_redirects=True)


def test_home_and_login_pages_render(client):
    assert client.get("/").status_code == 200
    assert client.get("/login").status_code == 200


def test_valid_demo_login_opens_dashboard(client):
    response = login(client)
    assert response.status_code == 200
    assert b"Welcome, alice" in response.data


def test_invalid_login_is_rejected(client):
    response = client.post("/login", data={"username": "alice", "password": "incorrect"})
    assert response.status_code == 200
    assert b"Login failed" in response.data


def test_dashboard_requires_authentication(client):
    response = client.get("/dashboard")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_vulnerable_idor_route_exposes_another_demo_users_note(client):
    login(client)
    response = client.get("/notes/2")
    assert response.status_code == 200
    assert b"Bob private training note" in response.data


def test_fixed_comparison_route_blocks_another_users_note(client):
    login(client)
    assert client.get("/secure-demo/2").status_code == 404


def test_fixed_comparison_route_allows_owner(client):
    login(client)
    response = client.get("/secure-demo/1")
    assert response.status_code == 200
    assert b"Alice private training note" in response.data


def test_search_reflects_training_input(client):
    response = client.get("/search?q=training-marker")
    assert response.status_code == 200
    assert b"training-marker" in response.data


def test_profile_requires_login(client):
    assert client.get("/profile").status_code == 302


def test_non_loopback_request_is_rejected(client):
    response = client.get("/", environ_base={"REMOTE_ADDR": "192.0.2.10"})
    assert response.status_code == 403


def test_logout_clears_session(client):
    login(client)
    client.get("/logout")
    assert client.get("/dashboard").status_code == 302
