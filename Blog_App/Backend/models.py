from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="user")  # user or admin
    is_admin = Column(Boolean, default=False)

    posts = relationship("Post", back_populates="owner", foreign_keys="Post.user_id")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  # pending, approved, rejected
    admin_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    owner = relationship("User", back_populates="posts", foreign_keys=[user_id])