
from fastapi import HTTPException,status,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session
from typing import List
from .. import schemas,models,oauth2
from sqlalchemy import func

router = APIRouter(prefix = "/posts",tags=['Posts'])

#This get_posts function return all posts from a particular owner 

#
@router.get("/",response_model=List[schemas.PostOut])
def get_posts(db: Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    result=db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(
        models.Vote,models.Post.id == models.Vote.post_id,isouter=True).group_by(models.Post.id).filter(models.Post.owner_id == curr_user.id).all()
    return result

@router.post("/", status_code = status.HTTP_201_CREATED,response_model=schemas.Post)
def create_posts(post:schemas.PostCreate,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    new_post = models.Post(owner_id=curr_user.id,**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id:int,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    curr_query = db.query(models.Post,func.count(models.Vote.post_id)).join(models.Vote,models.Post.id==models.Vote.post_id,isouter=True).group_by(models.Post.id).filter(models.Post.id==id).first()
    post,votes=curr_query
    if not curr_query:
        raise HTTPException(status_code = 404, detail= f"post with id {id} is not found")
    if not curr_query[0].owner_id == curr_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f'you are not Authorised to perform this action')
    return {'Post':post,'votes':votes}


@router.delete("/{id}",status_code= status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):
    to_be_deleted = db.query(models.Post).filter(models.Post.id == id).first()
    # curr_ind = find_ind(my_posts,id)
    if to_be_deleted ==None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"post with id {id} not found")
    if to_be_deleted.owner_id != curr_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action") 
    db.delete(to_be_deleted)
    db.commit()
    return {'deleted_post':to_be_deleted}

@router.put("/{id}",status_code=status.HTTP_200_OK,response_model=schemas.Post)
def update_post(id,new_post:schemas.PostUpdate,db:Session = Depends(get_db),curr_user:int=Depends(oauth2.get_current_user)):

    curr_query = db.query(models.Post).filter(models.Post.id == id)
    curr_post = curr_query.first()
    if curr_post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail=f"post with id {id} not found")
    if curr_post.owner_id!=curr_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not authorized to perform requested action")
    new_post = new_post.model_dump()
    curr_query.update(new_post)
    db.commit()
    return curr_query.first()