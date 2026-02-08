from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey

class Ticket(Base):
    __tablename__= "tickets"
    id: Mapped[int] = mapped_column(primary_key= True)
    title: Mapped[str] = mapped_column(String(30))
    description:Mapped[str] = mapped_column(String)
    status: Mapped[str] = mapped_column(String, default="TODO")

    project_id: Mapped[int] = mapped_column(ForeignKey('projects.id',ondelete = 'CASCADE'),
                                            nullable = False)
    created_by: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"),
                                            nullable = False)
    assigned_to: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"),
                                             nullable=True)
    project: Mapped["Project"] = relationship(back_populates="tickets")
    creator: Mapped["User"] = relationship(
        foreign_keys=[created_by],
        back_populates= "created_tickets"
    )
    assignee: Mapped["User | None"] = relationship(
        foreign_keys=[assigned_to],
        back_populates="assigned_tickets"
    )
    comments: Mapped[list["Comment"]] = relationship(
    back_populates="ticket",
    cascade="all, delete-orphan"
    )


