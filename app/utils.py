#Hashing your password and also verifying if the new password you entered after session expires is also the same

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"],deprecated="auto")

def password_hasher(password:str):
    return pwd_context.hash(password[:72])

def verify(password:str,hashed_password:str):
    return pwd_context.verify(password,hashed_password)