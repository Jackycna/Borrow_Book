from pydantic import BaseModel
from datetime import datetime
from app.User.schema import ResponseUser
from app.book.schema import BookResponse
from uuid import UUID


class BorrowBase(BaseModel):
    user_id:UUID
    book_id:UUID
    borrow_date:datetime
    return_date:datetime
    
class CreateBorrow(BorrowBase):
    pass

class ResponseBorrow(BorrowBase):
    id:UUID
    user:ResponseUser
    book:BookResponse
    class Config:
        from_attributes=True