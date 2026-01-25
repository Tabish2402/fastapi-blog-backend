from fastapi import APIRouter,Depends,status,HTTPException
from .. import models,schemas,database
from typing import List
from sqlalchemy.orm import Session
from blog.database import get_db
from ..repository import blog
from blog.oauth2 import get_current_user
router = APIRouter(
     
     tags=['Blogs']
)

@router.get("/",status_code=status.HTTP_200_OK,response_model=List[schemas.ShowBlog])
def get_all(db: Session = Depends(database.get_db),current_user:int=Depends(get_current_user)):
    return blog.get_all(db)
@router.get('/blog/{id}',status_code=status.HTTP_200_OK,response_model=schemas.ShowBlog)
def show(id:int,db:Session=Depends(database.get_db),current_user:int=Depends(get_current_user)):
   return blog.show(id,db)

@router.post('/blog',status_code=status.HTTP_201_CREATED)
def create(request:schemas.Blog,db:Session=Depends(get_db),current_user:int=Depends(get_current_user)):
     return blog.create(request,db,current_user.id)

@router.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(
    id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return blog.destroy(id, db, current_user.id)
     

@router.put('/blog/{id}')
def update(
    id: int,
    request: schemas.Blog,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return blog.update(id, request, db, current_user.id)

