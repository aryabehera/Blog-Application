from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models,schemas
from database import get_db
from utils import get_current_user

router = APIRouter(prefix="/posts",tags=["Posts"])

@router.post("/",response_model=schemas.PostOut)
def create_post(post:schemas.PostCreate,db:Session=Depends(get_db),current_user:models.User=Depends(get_current_user)):
    new_post = models.Post(
        title=post.title,
        content=post.content,
        user_id=current_user.id
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)


    return schemas.PostOut(
        id=new_post.id,
        title=new_post.title,
        content=new_post.content,
        author=current_user.username,
        status=new_post.status
    )

@router.get("/",response_model=List[schemas.PostOut])
def get_posts(db:Session=Depends(get_db)):
    posts = db.query(models.Post).all()
    return [
        schemas.PostOut(
            id=post.id,
            title=post.title,
            content=post.content,
            author=post.owner.username,
            status=post.status
        ) for post in posts
    ]

@router.get("/{post_id}",response_model=schemas.PostOut)
def get_post_by_id(post_id:int,db:Session=Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404,detail="Post not found")
    
    return schemas.PostOut(
        id=post.id,
        title=post.title,
        content=post.content,
        author=post.owner.username,
        status=post.status
    )

@router.put("/{post_id}",response_model=schemas.PostOut)
def update_post(post_id:int,updated_post:schemas.PostCreate,db:Session=Depends(get_db),current_user:models.User=Depends(get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404,detail="Post not found")
    
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403,detail="Not authorized to update this post")
    

    post.title = updated_post.title
    post.content = updated_post.content
    db.commit()
    db.refresh(post)

    return schemas.PostOut(
        id=post.id,
        title=post.title,
        content=post.content,
        author=current_user.username,
        status=post.status
    )


@router.delete("/{post_id}")
def delete_post(post_id:int,db:Session=Depends(get_db),current_user:models.User=Depends(get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404,detail="Post not found")
    
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403,detail="Not authorized to update this post")
    
    db.delete(post)
    db.commit()

    return {"detail":"Post deleted successfully"}