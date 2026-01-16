import pytest

class TestAdmin:
    """Test admin endpoints"""
    
    def setup_admin_and_login(self, client):
        """Helper to create admin and get token"""
        client.post(
            "/signup/",
            json={
                "username": "adminuser",
                "email": "admin@example.com",
                "password": "adminpass",
                "role": "admin"
            }
        )
        response = client.post(
            "/login/",
            data={
                "username": "adminuser",
                "password": "adminpass"
            }
        )
        return response.json()["access_token"]
    
    def setup_user_and_create_post(self, client):
        """Helper to create user and post"""
        client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "user@example.com",
                "password": "userpass",
                "role": "user"
            }
        )
        login_response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "userpass"
            }
        )
        user_token = login_response.json()["access_token"]
        post_response = client.post(
            "/posts/",
            json={"title": "Test Post", "content": "Test Content"},
            headers={"Authorization": f"Bearer {user_token}"}
        )
        return post_response.json()["id"]
    
    def test_get_pending_posts(self, client):
        """Test getting pending posts as admin"""
        admin_token = self.setup_admin_and_login(client)
        post_id = self.setup_user_and_create_post(client)
        
        response = client.get(
            "/admin/posts/pending",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["status"] == "pending"
    
    def test_approve_post(self, client):
        """Test approving a post as admin"""
        admin_token = self.setup_admin_and_login(client)
        post_id = self.setup_user_and_create_post(client)
        
        response = client.post(
            f"/admin/posts/{post_id}/approve",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "approved"
        assert "approved successfully" in data["detail"]
    
    def test_reject_post(self, client):
        """Test rejecting a post as admin"""
        admin_token = self.setup_admin_and_login(client)
        post_id = self.setup_user_and_create_post(client)
        
        response = client.post(
            f"/admin/posts/{post_id}/reject",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "rejected"
        assert "rejected successfully" in data["detail"]
    
    def test_get_approved_posts(self, client):
        """Test getting approved posts as admin"""
        admin_token = self.setup_admin_and_login(client)
        post_id = self.setup_user_and_create_post(client)
        
        # Approve the post
        client.post(
            f"/admin/posts/{post_id}/approve",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        
        response = client.get(
            "/admin/posts/approved",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["status"] == "approved"
    
    def test_get_rejected_posts(self, client):
        """Test getting rejected posts as admin"""
        admin_token = self.setup_admin_and_login(client)
        post_id = self.setup_user_and_create_post(client)
        
        # Reject the post
        client.post(
            f"/admin/posts/{post_id}/reject",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        
        response = client.get(
            "/admin/posts/rejected",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["status"] == "rejected"
    
    def test_admin_access_denied_for_user(self, client):
        """Test that regular user cannot access admin endpoints"""
        # Create regular user
        client.post(
            "/signup/",
            json={
                "username": "regularuser",
                "email": "user@example.com",
                "password": "userpass",
                "role": "user"
            }
        )
        login_response = client.post(
            "/login/",
            data={
                "username": "regularuser",
                "password": "userpass"
            }
        )
        user_token = login_response.json()["access_token"]
        
        # Try to access admin endpoint
        response = client.get(
            "/admin/posts/pending",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        assert response.status_code == 403
        assert "Admin access required" in response.json()["detail"]
    
    def test_approve_nonexistent_post(self, client):
        """Test approving non-existent post"""
        admin_token = self.setup_admin_and_login(client)
        
        response = client.post(
            "/admin/posts/9999/approve",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert response.status_code == 404
