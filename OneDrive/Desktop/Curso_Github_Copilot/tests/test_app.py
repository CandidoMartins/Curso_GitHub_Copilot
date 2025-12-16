import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert "Programming Class" in data
    assert "Gym Class" in data

def test_signup_for_activity():
    # Test successful signup
    response = client.post("/activities/Chess Club/signup?email=test@mergington.edu")
    assert response.status_code == 200
    assert "Signed up test@mergington.edu for Chess Club" in response.json()["message"]

    # Verify the participant was added
    response = client.get("/activities")
    data = response.json()
    assert "test@mergington.edu" in data["Chess Club"]["participants"]

def test_signup_for_nonexistent_activity():
    response = client.post("/activities/Nonexistent/signup?email=test@mergington.edu")
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"

def test_unregister_from_activity():
    # First, sign up
    client.post("/activities/Programming Class/signup?email=unregister@mergington.edu")
    
    # Then unregister
    response = client.delete("/activities/Programming Class/unregister?email=unregister@mergington.edu")
    assert response.status_code == 200
    assert "Unregistered unregister@mergington.edu from Programming Class" in response.json()["message"]

    # Verify removed
    response = client.get("/activities")
    data = response.json()
    assert "unregister@mergington.edu" not in data["Programming Class"]["participants"]

def test_unregister_not_registered():
    response = client.delete("/activities/Chess Club/unregister?email=notregistered@mergington.edu")
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not registered for this activity"

def test_unregister_nonexistent_activity():
    response = client.delete("/activities/Nonexistent/unregister?email=test@mergington.edu")
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"