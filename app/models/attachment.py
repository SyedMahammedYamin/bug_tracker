from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from app.database import Base

class Attachment(Base):
    __tablename__ = "attachments"

    id: Mapped[int] = mapped_column(primary_key=True)
    file_path: Mapped[str] = mapped_column(String)

    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id"))
    uploaded_by: Mapped[int] = mapped_column(ForeignKey("users.id"))

    ticket = relationship("Ticket")
    user = relationship("User")
