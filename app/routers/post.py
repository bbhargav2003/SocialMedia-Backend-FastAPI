
from fastapi import FastAPI,HTTPException,status,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session
from typing import List
from .. import schemas,models,oauth2

router = APIRouter(prefix = "/posts",tags=['Posts'])
@router.get("/",response_model=List[schemas.Post])
def get_posts(db: Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    posts = db.query(models.Post).all()
    return posts

@router.post("/", status_code = status.HTTP_201_CREATED,response_model=schemas.Post)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    new_post = models.Post(**post.model_dump())
    print(curr_user.email)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/{id}",response_model=schemas.Post)
def get_post(id:int,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    curr_post = db.query(models.Post).filter(models.Post.id == id).first()
    if not curr_post:
        raise HTTPException(status_code = 404, detail= f"post with id {id} is not found")
    return curr_post


@router.delete("/{id}",status_code= status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    to_be_deleted = db.query(models.Post).filter(models.Post.id == id).first()
    # curr_ind = find_ind(my_posts,id)
    if to_be_deleted ==None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"post with id {id} not found")
    db.delete(to_be_deleted)
    db.commit()
    return {'deleted_post':to_be_deleted}

@router.put("/{id}",status_code=status.HTTP_200_OK,response_model=schemas.Post)
def update_post(id,new_post:schemas.PostUpdate,db:Session = Depends(get_db),curr_userr:int=Depends(oauth2.get_current_user)):

    curr_query = db.query(models.Post).filter(models.Post.id == id)
    curr_post = curr_query.first()
    if curr_post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"post with id {id} not found")
    new_post = new_post.model_dump()
    curr_query.update(new_post)
    db.commit()
    return curr_query.first()