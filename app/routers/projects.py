from fastapi import APIRouter, Depends, HTTPException
from app.schemas.project import ProjectResponse, ProjectCreate
from sqlalchemy.orm import Session
from typing import Annotated
from app.database import get_db
from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.user import User
from app.core.permissions import require_roles
router= APIRouter(prefix="/projects")
@router.post("/",response_model=ProjectResponse)
def create_project(project: ProjectCreate, db:Annotated[Session, Depends(get_db)],
                   current_user: Annotated[User, Depends(require_roles("ADMIN"))]):
    existing = db.query(Project).filter(Project.name == project.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Project already exists")
    new_project = Project(
        name= project.name,
        description = project.description,
        owner_id = current_user.id
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    # ADD CREATOR AS PROJECT ADMIN MEMBER
    creator_member = ProjectMember(
        project_id=new_project.id,
        user_id=current_user.id,
        role="ADMIN"
    )
    db.add(creator_member)
    db.commit()
    return new_project
@router.get("/", response_model=list[ProjectResponse])
def list_projects(db: Annotated[Session, Depends(get_db)]):
    return db.query(Project).all()
