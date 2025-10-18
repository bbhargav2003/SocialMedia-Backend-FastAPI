from http.client import HTTPException
from fastapi import APIRouter, status, Depends
from app import oauth2
from .. import schemas, database, models
from sqlalchemy.orm import Session


router = APIRouter(prefix = "/votes",tags=['Votes'])

@router.post("/",status_code=status.HTTP_201_CREATED)
def votes(vote:schemas.Vote,db:Session =Depends(database.get_db),current_user:int=Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(vote.post_id==models.Post.id).first()
    if not post_query:
        raise HTTPException
    vote_query = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id,models.Vote.user_id==current_user.id)
    vote_found = vote_query.first()
    if vote.dir == 1:
        if vote_found:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {current_user.id} has already voted for the post {vote.post_id}")
        new_data = models.Vote(post_id = vote.post_id,user_id=current_user.id)
        db.add(new_data)
        db.commit()
        return {"message":"successfully added vote"}
    else:
        if not vote_found:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail =f"the user {current_user.id} did not vote on the post {vote.post_id}")
        db.delete(vote_found)
        db.commit()
        return {"message":"successfully removed vote"}
    