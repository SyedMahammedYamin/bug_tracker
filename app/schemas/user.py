from pydantic import BaseModel, ConfigDict

class Usercreate(BaseModel):
    username: str
    email : str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str
class UserResponse(BaseModel):
    id: int
    username: str
    role: str
   
    model_config=ConfigDict(from_attributes=True)
    