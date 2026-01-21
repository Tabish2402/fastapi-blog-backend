from pydantic import BaseModel
from typing import List, Optional
class Blog(BaseModel):
    title: str
    body: str
    
    model_config = {"from_attributes": True}
        


class User(BaseModel):
    name: str
    email: str
    password: str

class showUser(BaseModel):
    name: str
    email: str
    blogs: List[Blog] = []
    model_config = {"from_attributes": True}
        

class ShowBlog(Blog):
    id: int
    title: str
    body: str
    creator: showUser
    model_config = {"from_attributes": True}  

class  login(BaseModel):
    username: str   
    password: str       

class token(BaseModel):
    access_token: str
    token_type: str
    message: str

class TokenData(BaseModel):
    email: Optional[str]=None
    id: Optional[int] = None