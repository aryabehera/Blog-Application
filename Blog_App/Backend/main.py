from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
import database
from auth import router as auth_router
from routers.users import router as users_router
from routers.posts import router as posts_router
from routers.admin import router as admin_router


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Blog App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(posts_router)
app.include_router(admin_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Blog App API"}