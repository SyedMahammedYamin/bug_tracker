from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.ticket import Ticket
from app.models.project_member import ProjectMember
from app.schemas.ticket import TicketCreate, TicketResponse, TicketStatusUpdate
from app.models.user import User
from typing import Annotated
from app.core.dependencies import get_current_user
from app.core.permissions import require_roles

router = APIRouter(prefix="/tickets")
@router.post("/", response_model = TicketResponse)
def Create_ticket(
    ticket: TicketCreate,
    db:Annotated[ Session , Depends(get_db)],
    current_user: Annotated[User, Depends(require_roles("ADMIN", "DEV"))],
    ):
    new_ticket= Ticket(
        title=ticket.title,
        description=ticket.description,
        project_id=ticket.project_id,
        created_by=current_user.id,
        assigned_to=ticket.assigned_to
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket
@router.get("/project/{project_id}", response_model=list[TicketResponse])
def list_project_tickets(
    project_id : int,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(require_roles("ADMIN", "DEV", "VIEWER"))]
    ):
    return db.query(Ticket).filter(Ticket.project_id==project_id).all()

@router.delete("/{ticket_id}")
def delete_ticket(
    ticket_id: int,
    db: Annotated[Session , Depends(get_db)],
    current_user: Annotated[User , Depends(get_current_user)]
    ):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404)
    if (
        current_user.role != "ADMIN"
        and ticket.created_by != current_user.id
        and ticket.assigned_to != current_user.id
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed to delete this ticket"
        )
    db.delete(ticket)
    db.commit()
    return {"message": "Ticket deleted"}
# app/routers/tickets.py

@router.patch("/{ticket_id}")
def update_ticket_status(
    ticket_id: int,
    ticket_data: dict,  # expects {"status": "TODO/IN_PROGRESS/DONE"}
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    # Only creator or assignee or admin can update
    if ticket.created_by != current_user.id and ticket.assigned_to != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    ticket.status = ticket_data.get("status", ticket.status)
    db.commit()
    db.refresh(ticket)
    return ticket
@router.patch("/{ticket_id}/status")
def update_ticket_status(
    ticket_id: int,
    data: TicketStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "DEV")),
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.status = data.status
    db.commit()
    db.refresh(ticket)
    return ticket
@router.patch("/{ticket_id}/assign")
def assign_ticket(
    ticket_id: int,
    user_id: Optional[int] = Query(default=None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    # permission check
    member = db.query(ProjectMember).filter(
        ProjectMember.project_id == ticket.project_id,
        ProjectMember.user_id == current_user.id,
        ProjectMember.role.in_(["ADMIN", "DEV"])
    ).first()
    if not member:
        raise HTTPException(status_code=403, detail="Not allowed")
    # UNASSIGN
    if user_id is None:
        ticket.assigned_to = None
        db.commit()
        return {"ticket_id": ticket.id, "assigned_to": None}
    #  ASSIGN
    assignee = db.query(User).filter(User.id == user_id).first()
    if not assignee:
        raise HTTPException(status_code=404, detail="User not found")

    ticket.assigned_to = user_id
    db.commit()

    return {"ticket_id": ticket.id, "assigned_to": user_id}