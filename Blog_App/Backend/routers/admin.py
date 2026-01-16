from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db
from utils import get_current_user

router = APIRouter(prefix="/admin", tags=["Admin"])

# Helper function to check if user is admin
def verify_admin(current_user: models.User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized. Admin access required.")
    return current_user

# Get all pending posts
@router.get("/posts/pending", response_model=List[schemas.PostOut])
def get_pending_posts(db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    posts = db.query(models.Post).filter(models.Post.status == "pending").all()
    return [
        schemas.PostOut(
            id=post.id,
            title=post.title,
            content=post.content,
            author=post.owner.username,
            status=post.status
        ) for post in posts
    ]

# Approve a post
@router.post("/posts/{post_id}/approve")
def approve_post(post_id: int, db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.status = "approved"
    post.admin_id = admin.id
    db.commit()
    db.refresh(post)
    
    return {"detail": "Post approved successfully", "post_id": post.id, "status": post.status}

# Reject a post
@router.post("/posts/{post_id}/reject")
def reject_post(post_id: int, db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.status = "rejected"
    post.admin_id = admin.id
    db.commit()
    db.refresh(post)
    
    return {"detail": "Post rejected successfully", "post_id": post.id, "status": post.status}

# Get all approved posts
@router.get("/posts/approved", response_model=List[schemas.PostOut])
def get_approved_posts(db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    posts = db.query(models.Post).filter(models.Post.status == "approved").all()
    return [
        schemas.PostOut(
            id=post.id,
            title=post.title,
            content=post.content,
            author=post.owner.username,
            status=post.status
        ) for post in posts
    ]

# Get all rejected posts
@router.get("/posts/rejected", response_model=List[schemas.PostOut])
def get_rejected_posts(db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    posts = db.query(models.Post).filter(models.Post.status == "rejected").all()
    return [
        schemas.PostOut(
            id=post.id,
            title=post.title,
            content=post.content,
            author=post.owner.username,
            status=post.status
        ) for post in posts
    ]

# Get post details by ID
@router.get("/posts/{post_id}", response_model=schemas.PostOut)
def get_post_details(post_id: int, db: Session = Depends(get_db), admin: models.User = Depends(verify_admin)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return schemas.PostOut(
        id=post.id,
        title=post.title,
        content=post.content,
        author=post.owner.username,
        status=post.status
    )
