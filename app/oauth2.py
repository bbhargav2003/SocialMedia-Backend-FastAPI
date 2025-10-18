from jose import JWTError,jwt
from datetime import timedelta, datetime, timezone
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer
from app import database
from . import schemas,models
from sqlalchemy.orm import Session
from .config import settings

oauth2_scheme=OAuth2PasswordBearer("login")
#SecretKey
SECRET_KEY = settings.secret_key

#exptime
EXPIRATION_TIME_IN_MIN = settings.access_token_expire_minutes

#Algorithm
ALGORITHM = settings.algorithm

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc)+timedelta(minutes=EXPIRATION_TIME_IN_MIN)
    to_encode.update({"expiration_date":expire.timestamp()})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str,Credentials_Error):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id:str = payload.get("user_id")
        if id is None:
            raise Credentials_Error
        token_data = schemas.TokenData(id=str(id))
    except JWTError:
        raise Credentials_Error
    return token_data

def get_current_user(token:str = Depends(oauth2_scheme),db:Session = Depends(database.get_db )):
    credentials_Error= HTTPException(status_code =status.HTTP_401_UNAUTHORIZED,detail=f"Could not validate Credentialas",headers={"WWW-Authenticate":"Bearer"})
    token = verify_access_token(token,credentials_Error)
    user = db.query(models.User).filter(models.User.id == token.id).first()
    return user
