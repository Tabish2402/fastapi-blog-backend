from sqlalchemy.orm import Session
from blog import models,schemas,database
from fastapi import HTTPException,status
from typing import List 


def get_all(db:Session):
    
    blogs=db.query(models.Blog).all()
    return blogs

def create(request:schemas.Blog,db:Session,user_id:int):
     new_blog=models.Blog(title=request.title,body=request.body,user_id=user_id)
     db.add(new_blog)
     db.commit()
     db.refresh(new_blog)
     return new_blog

def destroy(id:int,db:Session):
     blog=db.query(models.Blog).filter(models.Blog.id==id).delete(synchronize_session=False)
     db.commit()
     return 'done'

def update(id:int,request:schemas.Blog,db:Session):
      blog= db.query(models.Blog).filter(models.Blog.id==id)
      if not blog.first():
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
      blog.update(request.dict())
     
      db.commit() 
      return 'updated'

def show(id:int,db:Session):
      return db.query(models.Blog).filter(models.Blog.id==id).first()