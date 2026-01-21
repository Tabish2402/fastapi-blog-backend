from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from blog import schemas, database, hashing, models
from blog.database import get_db
from typing import List
from blog.hashing import Hash
from ..repository import user
router = APIRouter()

@router.post("/user",response_model=schemas.showUser,tags=['users'])
def create_user(request: schemas.User, db: Session = Depends(get_db)):
   return user.create(request,db)

   

@router.get("/user/{id}",response_model=schemas.showUser,tags=['users'])
def get_user(id: int, db: Session = Depends(get_db)):
    return user.show(id,db)