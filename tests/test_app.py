from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities():
    # Arrange
    # (no special setup required)

    # Act
    resp = client.get("/activities")

    # Assert
    assert resp.status_code == 200
    data = resp.json()
    assert "Chess Club" in data


def test_signup_and_unregister(reset_state):
    # Arrange
    activity = "Chess Club"
    email = "test@example.com"

    # Act (signup)
    r = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert (signup)
    assert r.status_code == 200
    assert email in client.get("/activities").json()[activity]["participants"]

    # Act (unregister)
    r2 = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert (unregister)
    assert r2.status_code == 200
    assert email not in client.get("/activities").json()[activity]["participants"]


def test_signup_nonexistent_activity(reset_state):
    # Arrange
    activity = "Nonexistent Club"
    email = "x@x.com"

    # Act
    r = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert r.status_code == 404


def test_signup_already_signed(reset_state):
    # Arrange
    activity = "Chess Club"
    email = "michael@mergington.edu"  # already registered in sample data

    # Act
    r = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert r.status_code == 400
