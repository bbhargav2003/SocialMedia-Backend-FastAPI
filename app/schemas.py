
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

class Post(PostBase):
    pass 
    id : int
    created_at : datetime
    class Config:
        orm_mode = True


class CreateUser(BaseModel):
    email : EmailStr
    password : str

class UserOut(BaseModel):
    id : int
    email: EmailStr
    created_at : datetime
    class Config:
        orm_mode = True

class LoginCred(CreateUser):
    pass

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[str] = None
    