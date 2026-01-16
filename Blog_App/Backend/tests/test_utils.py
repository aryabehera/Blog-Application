import pytest
from utils import create_token
from jose import jwt

class TestUtils:
    """Test utility functions"""
    
    def test_create_token(self):
        """Test token creation"""
        user_id = 1
        token = create_token(user_id)
        
        assert token is not None
        assert isinstance(token, str)
        
        # Decode and verify token
        from utils import SECRET_KEY, ALGORITHM
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        assert payload["user_id"] == user_id
    
    def test_get_current_user(self, client, db_session):
        """Test getting current user from token"""
        # Create user
        response = client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "user"
            }
        )
        
        # Login to get token
        login_response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "testpass123"
            }
        )
        token = login_response.json()["access_token"]
        
        # Use token to access protected endpoint
        posts_response = client.post(
            "/posts/",
            json={"title": "Test", "content": "Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert posts_response.status_code == 200
    
    def test_invalid_token(self, client):
        """Test with invalid token"""
        response = client.post(
            "/posts/",
            json={"title": "Test", "content": "Content"},
            headers={"Authorization": "Bearer invalid_token"}
        )
        assert response.status_code == 401
