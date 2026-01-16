from fastapi import APIRouter,HTTPException,Depends, Form
from sqlalchemy.orm import Session
import models,schemas
from database import get_db
from passlib.context import CryptContext
from utils import create_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(tags=["Authentication"])

@router.post("/signup/",response_model=schemas.UserOut)
def signup(user:schemas.UserCreate,db:Session=Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already registered")
    
    # Validate role
    if user.role not in ["user", "admin"]:
        raise HTTPException(status_code=400, detail="Role must be 'user' or 'admin'")
    
    hashed_password = pwd_context.hash(user.password)

    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hashed_password,
        role=user.role,
        is_admin=(user.role == "admin")
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login/")
def login(username: str = Form(...), password: str = Form(...), db:Session=Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == username).first()
    if not db_user or not pwd_context.verify(password, db_user.password):
        raise HTTPException(status_code=401,detail="Invalid username or password")
    
    token = create_token(db_user.id)
    return {
        "access_token": token, 
        "token_type": "bearer",
        "user": {
            "id": db_user.id, 
            "username": db_user.username,
            "role": db_user.role
        }
    }
