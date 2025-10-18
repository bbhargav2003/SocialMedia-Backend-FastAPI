
from datetime import datetime
from typing import Optional
from pydantic import BaseModel,EmailStr


class PostBase(BaseModel):
    content : str
    title : str
    published: bool

class PostCreate(PostBase):
    pass 

class PostUpdate(PostBase):
    pass 

class UserOut(BaseModel):
    id : int
    email: EmailStr
    created_at : datetime
    class Config:
        from_attributes = True
class Post(PostBase):
    id:int
    created_at : datetime
    owner_id : int
    class Config:
        from_attributes = True

class PostOut(BaseModel):
    votes:int
    Post:Post
    class Config:
        from_attributes = True
        
class CreateUser(BaseModel):
    email : EmailStr
    password : str


class LoginCred(CreateUser):
    pass

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[str] = None

class Vote(BaseModel):
    post_id:int
    dir:int