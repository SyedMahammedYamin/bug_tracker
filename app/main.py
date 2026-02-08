from fastapi import FastAPI
from app.routers import auth, projects, tickets, project_members, comments, attachments, users
# from app.models import user   # to create table in database
# from app.database import Base , engine#

# create tables
# Base.metadata.create_all(bind=engine)
app = FastAPI()
from fastapi.staticfiles import StaticFiles

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
async def root():
    return {"message": "System is set to go."}
#CORS (Cross-Origin Resource Sharing)
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(tickets.router)
app.include_router(project_members.router)
app.include_router(comments.router)
app.include_router(attachments.router)
app.include_router(users.router)
