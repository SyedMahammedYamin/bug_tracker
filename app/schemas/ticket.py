from pydantic import BaseModel, ConfigDict
from typing import Optional
class TicketCreate(BaseModel):
    title: str
    description : str
    project_id: int
    assigned_to: Optional[int] =None
class AssigneeOut(BaseModel):
    id: int
    username: str

    model_config = ConfigDict(from_attributes=True)
class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    project_id: int
    assigned_to: Optional[int] = None
    assignee: Optional[AssigneeOut] = None

    model_config = ConfigDict(from_attributes=True)
class TicketStatusUpdate(BaseModel):
    status: str
   