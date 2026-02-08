from fastapi import HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.models.project_member import ProjectMember
from app.models.project import Project
from app.core.dependencies import get_current_user
from app.models.user import User
# from typing import Annotated
def check_project_role(
    db: Session,
    project_id: int,
    user_id: int,
    allowed_roles: list[str]
):
    # Project creator = ADMIN
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    if project.owner_id == user_id:
        return  # creator always allowed
    # Check project_members table
    member = db.query(ProjectMember).filter(
        ProjectMember.project_id == project_id,
        ProjectMember.user_id == user_id
    ).first()
    if not member or member.role not in allowed_roles:
        raise HTTPException(status_code=403, detail="Permission denied")

def require_roles(*allowed_roles: str):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action"
            )
        return current_user
    return role_checker