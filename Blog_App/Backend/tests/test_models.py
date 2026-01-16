import pytest
from sqlalchemy.orm import Session
import models
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class TestModels:
    """Test database models"""
    
    def test_create_user(self, db_session):
        """Test creating a user"""
        user = models.User(
            username="testuser",
            email="test@example.com",
            password=pwd_context.hash("password123"),
            role="user",
            is_admin=False
        )
        db_session.add(user)
        db_session.commit()
        db_session.refresh(user)
        
        assert user.id is not None
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.role == "user"
        assert user.is_admin is False
    
    def test_create_admin_user(self, db_session):
        """Test creating an admin user"""
        admin = models.User(
            username="adminuser",
            email="admin@example.com",
            password=pwd_context.hash("adminpass"),
            role="admin",
            is_admin=True
        )
        db_session.add(admin)
        db_session.commit()
        db_session.refresh(admin)
        
        assert admin.id is not None
        assert admin.role == "admin"
        assert admin.is_admin is True
    
    def test_create_post(self, db_session):
        """Test creating a post"""
        # Create user first
        user = models.User(
            username="testuser",
            email="test@example.com",
            password=pwd_context.hash("password123"),
            role="user",
            is_admin=False
        )
        db_session.add(user)
        db_session.commit()
        
        # Create post
        post = models.Post(
            title="Test Post",
            content="This is test content",
            user_id=user.id,
            status="pending"
        )
        db_session.add(post)
        db_session.commit()
        db_session.refresh(post)
        
        assert post.id is not None
        assert post.title == "Test Post"
        assert post.content == "This is test content"
        assert post.status == "pending"
        assert post.user_id == user.id
    
    def test_user_post_relationship(self, db_session):
        """Test relationship between user and posts"""
        # Create user
        user = models.User(
            username="testuser",
            email="test@example.com",
            password=pwd_context.hash("password123"),
            role="user"
        )
        db_session.add(user)
        db_session.commit()
        
        # Create posts
        post1 = models.Post(title="Post 1", content="Content 1", user_id=user.id)
        post2 = models.Post(title="Post 2", content="Content 2", user_id=user.id)
        db_session.add_all([post1, post2])
        db_session.commit()
        
        # Verify relationship
        assert len(user.posts) == 2
        assert post1.owner.username == "testuser"
        assert post2.owner.username == "testuser"
    
    def test_post_status_default(self, db_session):
        """Test that post status defaults to pending"""
        user = models.User(
            username="testuser",
            email="test@example.com",
            password=pwd_context.hash("password123"),
            role="user"
        )
        db_session.add(user)
        db_session.commit()
        
        post = models.Post(
            title="Test Post",
            content="Content",
            user_id=user.id
        )
        db_session.add(post)
        db_session.commit()
        db_session.refresh(post)
        
        assert post.status == "pending"
