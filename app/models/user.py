from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
# from app.models.project import Project
class User(Base):
    __tablename__="users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(30),unique=True,index=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, default= "Developer")

    projects: Mapped[list["Project"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan"
    )
    created_tickets: Mapped[list["Ticket"]] = relationship(
        foreign_keys="Ticket.created_by",
        back_populates="creator"
    ) 
    assigned_tickets: Mapped[list["Ticket"]] = relationship(
        foreign_keys="Ticket.assigned_to",
        back_populates="assignee"
    )
    comments: Mapped[list["Comment"]] = relationship(
    back_populates="user",
    cascade="all, delete-orphan"
    )

