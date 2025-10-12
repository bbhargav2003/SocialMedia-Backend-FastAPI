from fastapi import APIRouter,Depends,status,HTTPException,Response
from sqlalchemy.orm import Session
from ..database import get_db
from ..import schemas,models,utils,oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(tags=['Authentication'])

@router.post('/login',response_model=schemas.Token)

def login(cred:OAuth2PasswordRequestForm=Depends(),db:Session = Depends(get_db)):
    curr = db.query(models.User).filter(models.User.email==cred.username).first()
    if not curr:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid Credentials")
    if not utils.verify(cred.password,curr.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Invaid Credentials")
    
    #create a token (data is nothin but the payload)
    access_token = oauth2.create_access_token(data={"user_id":curr.id})
    return {"access_token": access_token,"token_type":"bearer"}
    #return Token
