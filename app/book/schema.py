from pydantic import BaseModel
from uuid import UUID
class BookBase(BaseModel):
    titile:str
    author:str
    available_copies:int
    category:str

class BookCreate(BookBase):
    pass
   

class BookResponse(BookBase):
    id:UUID
    class config:
        from_attributes=True