import pytest

class TestUsers:
    """Test user endpoints"""
    
    def test_get_all_users(self, client):
        """Test getting all users"""
        # Create some users
        client.post(
            "/signup/",
            json={
                "username": "user1",
                "email": "user1@example.com",
                "password": "pass123",
                "role": "user"
            }
        )
        client.post(
            "/signup/",
            json={
                "username": "user2",
                "email": "user2@example.com",
                "password": "pass456",
                "role": "user"
            }
        )
        # Get all users
        response = client.get("/users/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert any(user["username"] == "user1" for user in data)
        assert any(user["username"] == "user2" for user in data)
    
    def test_get_users_empty(self, client):
        """Test getting users when none exist"""
        response = client.get("/users/")
        assert response.status_code == 200
        assert response.json() == []
