from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role: str = "user"  # default role is "user"

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: str
    is_admin: bool = False

    class Config:
        from_attributes = True

class PostCreate(BaseModel):
    title: str
    content: str

class PostOut(BaseModel):
    id: int
    title: str
    content: str
    author: str
    status: str = "pending"

    class Config:
        from_attributes = True

class PostApprovalUpdate(BaseModel):
    status: str  # approved or rejected

