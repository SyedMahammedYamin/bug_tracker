from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app.schemas.project_member import AddMember
from app.models.project_member import ProjectMember
from app.core.dependencies import get_current_user
from app.core.permissions import check_project_role
from app.models.user import User

router = APIRouter(prefix="/projects/{project_id}/members", tags=["Project Members"])

@router.get("/")
def get_project_members(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Any project member (ADMIN / DEV / VIEWER) can view team
    """
    check_project_role(
        db,
        project_id,
        current_user.id,
        ["ADMIN", "DEV", "VIEWER"]
    )

    members = (
        db.query(ProjectMember)
        .filter(ProjectMember.project_id == project_id)
        .all()

    )

    result = []
    for m in members:
        # fetch user explicitly to avoid lazy-loading/session problems
        user = db.query(User).filter(User.id == m.user_id).first()
        if not user:
            # data inconsistency — skip
            continue
        result.append({
            "user_id": m.user_id,
            "role": m.role,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
            },
        })

    return result
@router.post("/")
def add_member(
    project_id: int,
    data: AddMember,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Only ADMIN can add members.
    Returns created member object with user info.
    """
    check_project_role(db, project_id, current_user.id, ["ADMIN"])

    # ensure user exists
    user = db.query(User).filter(User.id == data.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # create member
    member = ProjectMember(
        project_id=project_id,
        user_id=data.user_id,
        role=data.role
    )
    db.add(member)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        # member already exists (unique constraint may exist) – return 409
        existing = db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == data.user_id
        ).first()
        if existing:
            return {
                "user_id": existing.user_id,
                "role": existing.role,
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                }
            }
        raise HTTPException(status_code=500, detail="Failed to add member")

    # refresh to be safe (not strictly needed since we queried User separately)
    db.refresh(member)

    return {
        "user_id": member.user_id,
        "role": member.role,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
        },
    }