from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
class ProjectMember(Base):
    __tablename__="project_members"
    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int]=mapped_column(ForeignKey("projects.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    role: Mapped[str] = mapped_column(String, default="Developer")
    