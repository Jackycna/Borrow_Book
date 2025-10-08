from pydantic import BaseModel
from uuid import UUID


class UserBase(BaseModel):
    name:str
    email:str

class CreateUser(UserBase):
    password:str

    class Config:
        from_attributes=True

class ResponseUser(UserBase):
    id:UUID
    class Config:
        from_attributes=True


class Loginuser(BaseModel):
    email:str
    password:str
