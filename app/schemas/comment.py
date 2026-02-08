from pydantic import BaseModel, ConfigDict
from typing import Optional

class CommentCreate(BaseModel):
    content: str
    parent_id: Optional[int] = None

class CommentResponse(BaseModel):
    id: int
    content: str
    user_id: int
    parent_id: Optional[int]

    model_config=  ConfigDict(from_attributes=True)
