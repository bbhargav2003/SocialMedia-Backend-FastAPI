from .. import models,schemas,utils
from fastapi import FastAPI,HTTPException,status,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/users", tags=['User'])
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user:schemas.CreateUser,db:Session =Depends(get_db)):

    #hash the password
    user.password = utils.password_hasher(user.password)

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}",response_model=schemas.UserOut)
def get_user(id:int,db:Session=Depends(get_db)):
    the_user = db.query(models.User).filter(models.User.id==id).first()
    if not the_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,details=f"the user with id : {id} doesn't exist")
    return the_user