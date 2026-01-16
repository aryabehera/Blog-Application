import pytest
from passlib.context import CryptContext
import models

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class TestAuth:
    """Test authentication endpoints"""
    
    def test_signup_user(self, client):
        """Test user signup"""
        response = client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "user"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "testuser"
        assert data["email"] == "test@example.com"
        assert data["role"] == "user"
        assert data["is_admin"] is False
    
    def test_signup_admin(self, client):
        """Test admin signup"""
        response = client.post(
            "/signup/",
            json={
                "username": "adminuser",
                "email": "admin@example.com",
                "password": "adminpass123",
                "role": "admin"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "adminuser"
        assert data["role"] == "admin"
        assert data["is_admin"] is True
    
    def test_signup_duplicate_email(self, client):
        """Test signup with duplicate email"""
        client.post(
            "/signup/",
            json={
                "username": "user1",
                "email": "test@example.com",
                "password": "pass123",
                "role": "user"
            }
        )
        response = client.post(
            "/signup/",
            json={
                "username": "user2",
                "email": "test@example.com",
                "password": "pass456",
                "role": "user"
            }
        )
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"]
    
    def test_signup_invalid_role(self, client):
        """Test signup with invalid role"""
        response = client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "superuser"
            }
        )
        assert response.status_code == 400
        assert "must be 'user' or 'admin'" in response.json()["detail"]
    
    def test_login_success(self, client):
        """Test successful login"""
        # First signup
        client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "user"
            }
        )
        # Then login
        response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "testpass123"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["user"]["username"] == "testuser"
        assert data["user"]["role"] == "user"
    
    def test_login_wrong_password(self, client):
        """Test login with wrong password"""
        client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "correctpass",
                "role": "user"
            }
        )
        response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "wrongpass"
            }
        )
        assert response.status_code == 401
        assert "Invalid username or password" in response.json()["detail"]
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent user"""
        response = client.post(
            "/login/",
            data={
                "username": "nonexistent",
                "password": "password123"
            }
        )
        assert response.status_code == 401
