from app.database.database import Base
from sqlalchemy import Column,Integer,ForeignKey,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import UUID

class Borrow(Base):
    __tablename__="Borrows"
    id=Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id=Column(UUID,ForeignKey("Users.id"))
    book_id=Column(UUID,ForeignKey("Books.id"))
    borrow_date=Column(DateTime,default=datetime.utcnow)
    return_date=Column(DateTime,nullable=True)
    user=relationship("User",back_populates="borrow")
    book=relationship("Book",back_populates="borrow")