import pytest

class TestIntegration:
    """Integration tests for complete workflows"""
    
    def test_complete_user_workflow(self, client):
        """Test complete user workflow: signup -> login -> create post"""
        # Signup
        signup_response = client.post(
            "/signup/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "testpass123",
                "role": "user"
            }
        )
        assert signup_response.status_code == 200
        
        # Login
        login_response = client.post(
            "/login/",
            data={
                "username": "testuser",
                "password": "testpass123"
            }
        )
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        
        # Create post
        post_response = client.post(
            "/posts/",
            json={"title": "My First Post", "content": "Hello World!"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert post_response.status_code == 200
        assert post_response.json()["status"] == "pending"
    
    def test_admin_approval_workflow(self, client):
        """Test complete admin workflow: user creates post -> admin approves"""
        # User signup and create post
        client.post(
            "/signup/",
            json={
                "username": "user",
                "email": "user@example.com",
                "password": "userpass",
                "role": "user"
            }
        )
        user_login = client.post(
            "/login/",
            data={"username": "user", "password": "userpass"}
        )
        user_token = user_login.json()["access_token"]
        
        post_response = client.post(
            "/posts/",
            json={"title": "User Post", "content": "Content"},
            headers={"Authorization": f"Bearer {user_token}"}
        )
        post_id = post_response.json()["id"]
        
        # Admin signup and approve post
        client.post(
            "/signup/",
            json={
                "username": "admin",
                "email": "admin@example.com",
                "password": "adminpass",
                "role": "admin"
            }
        )
        admin_login = client.post(
            "/login/",
            data={"username": "admin", "password": "adminpass"}
        )
        admin_token = admin_login.json()["access_token"]
        
        # Check pending posts
        pending_response = client.get(
            "/admin/posts/pending",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert len(pending_response.json()) == 1
        
        # Approve post
        approve_response = client.post(
            f"/admin/posts/{post_id}/approve",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert approve_response.status_code == 200
        assert approve_response.json()["status"] == "approved"
        
        # Verify approved posts
        approved_response = client.get(
            "/admin/posts/approved",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert len(approved_response.json()) == 1
    
    def test_multiple_users_posts(self, client):
        """Test multiple users creating posts"""
        users = [
            {"username": "user1", "email": "user1@example.com", "password": "pass1"},
            {"username": "user2", "email": "user2@example.com", "password": "pass2"}
        ]
        
        for user_data in users:
            # Signup
            client.post(
                "/signup/",
                json={**user_data, "role": "user"}
            )
            # Login
            login_response = client.post(
                "/login/",
                data={"username": user_data["username"], "password": user_data["password"]}
            )
            token = login_response.json()["access_token"]
            
            # Create post
            client.post(
                "/posts/",
                json={"title": f"Post by {user_data['username']}", "content": "Content"},
                headers={"Authorization": f"Bearer {token}"}
            )
        
        # Get all posts
        all_posts = client.get("/posts/")
        assert len(all_posts.json()) == 2
