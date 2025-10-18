
from fastapi import FastAPI
from .routers import post,user,auth,vote
from fastapi.middleware.cors import CORSMiddleware

#We will no longer be needing this as we have the alebic to create the tables and update the schema ccordinly with time, this one is for creating tables with a proper schema defined upfront
#models.Base.metadata.create_all(bind=engine)

app = FastAPI()

#here you're gonna write all the domains list that can talk to our API
origins = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)




