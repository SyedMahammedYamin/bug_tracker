from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
# from app.models.user import User

class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True)
    description: Mapped[str] = mapped_column(String)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id")) #https://docs.sqlalchemy.org/en/21/orm/self_referential.html
    owner: Mapped["User"]= relationship(back_populates='projects')

    tickets: Mapped[list["Ticket"]]= relationship(
        back_populates="project",
        cascade="all, delete"
    )