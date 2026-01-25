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

def destroy(id: int, db: Session, user_id: int):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    if blog.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to delete this blog"
        )

    db.delete(blog)
    db.commit()

def update(id: int, request: schemas.Blog, db: Session, user_id: int):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    if blog.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to edit this blog"
        )

    blog.title = request.title
    blog.body = request.body
    db.commit()

    return blog


def show(id:int,db:Session):
      return db.query(models.Blog).filter(models.Blog.id==id).first()