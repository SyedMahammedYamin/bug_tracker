from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from uuid import uuid4
import shutil
import os

from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.attachment import Attachment

router = APIRouter(prefix="/tickets/{ticket_id}/attachments", tags=["Attachments"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/")
def upload_file(
    ticket_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    filename = f"{uuid4()}_{file.filename}"
    filepath = f"{UPLOAD_DIR}/{filename}"

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    attachment = Attachment(
        file_path=filepath,
        ticket_id=ticket_id,
        uploaded_by=user.id
    )

    db.add(attachment)
    db.commit()
    db.refresh(attachment)

    return {"file_path": f"/uploads/{filename}"}
# ---------------- LIST FILES ----------------
@router.get("/")
def list_attachments(
    ticket_id: int,
    db: Session = Depends(get_db),
    user = Depends(get_current_user),
):
    attachments = (
        db.query(Attachment)
        .filter(Attachment.ticket_id == ticket_id)
        .all()
    )

    result = []
    for a in attachments:
        # normalize old Windows paths if any
        clean_path = a.file_path.replace("\\", "/")

        result.append({
            "id": a.id,
            "file_path": f"/{clean_path}",
            "uploaded_by": a.uploaded_by,
        })

    return result