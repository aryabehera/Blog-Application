import pytest

class TestPosts:
    """Test post endpoints"""
    
    def setup_user_and_login(self, client):
        """Helper to create user and get token"""
        client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "user"
            }
        )
        response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "testpass123"
            }
        )
        return response.json()["access_token"]
    
    def test_create_post(self, client):
        """Test creating a post"""
        token = self.setup_user_and_login(client)
        response = client.post(
            "/posts/",
            json={
                "title": "Test Post",
                "content": "This is test content"
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Test Post"
        assert data["content"] == "This is test content"
        assert data["status"] == "pending"
        assert data["author"] == "testuser"
    
    def test_create_post_unauthorized(self, client):
        """Test creating post without authentication"""
        response = client.post(
            "/posts/",
            json={
                "title": "Test Post",
                "content": "This is test content"
            }
        )
        assert response.status_code == 401
    
    def test_get_all_posts(self, client):
        """Test getting all posts"""
        token = self.setup_user_and_login(client)
        # Create posts
        client.post(
            "/posts/",
            json={"title": "Post 1", "content": "Content 1"},
            headers={"Authorization": f"Bearer {token}"}
        )
        client.post(
            "/posts/",
            json={"title": "Post 2", "content": "Content 2"},
            headers={"Authorization": f"Bearer {token}"}
        )
        # Get all posts
        response = client.get("/posts/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_get_post_by_id(self, client):
        """Test getting a specific post"""
        token = self.setup_user_and_login(client)
        # Create post
        create_response = client.post(
            "/posts/",
            json={"title": "Test Post", "content": "Test Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        post_id = create_response.json()["id"]
        # Get post by ID
        response = client.get(f"/posts/{post_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == post_id
        assert data["title"] == "Test Post"
    
    def test_get_post_not_found(self, client):
        """Test getting non-existent post"""
        response = client.get("/posts/9999")
        assert response.status_code == 404
    
    def test_update_post(self, client):
        """Test updating a post"""
        token = self.setup_user_and_login(client)
        # Create post
        create_response = client.post(
            "/posts/",
            json={"title": "Original Title", "content": "Original Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        post_id = create_response.json()["id"]
        # Update post
        response = client.put(
            f"/posts/{post_id}",
            json={"title": "Updated Title", "content": "Updated Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["content"] == "Updated Content"
    
    def test_update_post_unauthorized(self, client):
        """Test updating post without authentication"""
        token = self.setup_user_and_login(client)
        # Create post
        create_response = client.post(
            "/posts/",
            json={"title": "Test Post", "content": "Test Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        post_id = create_response.json()["id"]
        # Try to update without auth
        response = client.put(
            f"/posts/{post_id}",
            json={"title": "Updated Title", "content": "Updated Content"}
        )
        assert response.status_code == 401
    
    def test_delete_post(self, client):
        """Test deleting a post"""
        token = self.setup_user_and_login(client)
        # Create post
        create_response = client.post(
            "/posts/",
            json={"title": "Test Post", "content": "Test Content"},
            headers={"Authorization": f"Bearer {token}"}
        )
        post_id = create_response.json()["id"]
        # Delete post
        response = client.delete(
            f"/posts/{post_id}",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        assert "deleted successfully" in response.json()["detail"]
    
    def test_delete_post_not_found(self, client):
        """Test deleting non-existent post"""
        token = self.setup_user_and_login(client)
        response = client.delete(
            "/posts/9999",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 404
