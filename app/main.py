

from fastapi import FastAPI,HTTPException,status,Depends
from fastapi.params import Body
from . import models
from .database import engine
from .routers import post,user,auth

from . import schemas
from . import utils
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)




