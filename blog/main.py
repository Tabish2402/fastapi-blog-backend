from fastapi import FastAPI,Depends,status,HTTPException
from blog import schemas,models,hashing
from blog.database import engine,get_db
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .routers import blog,user,authentication
from fastapi.middleware.cors import CORSMiddleware


app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # your React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=engine)

app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)



