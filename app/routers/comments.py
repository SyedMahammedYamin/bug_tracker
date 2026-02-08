from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.comment import CommentCreate, CommentResponse
from app.models.comment import Comment
from app.models.ticket import Ticket
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/tickets/{ticket_id}/comments", tags=["Comments"])

@router.post("/", response_model=CommentResponse)
def add_comment(
    ticket_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    comment = Comment(
        content=data.content,
        ticket_id=ticket_id,
        user_id=current_user.id,
        parent_id=data.parent_id
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@router.get("/", response_model=list[CommentResponse])
def list_comments(
    ticket_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Comment).filter(
        Comment.ticket_id == ticket_id
    ).all()
