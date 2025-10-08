from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
from app.database.database import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID


class Book(Base):
    __tablename__="Books"
    id=Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    titile=Column(String,nullable=False,unique=True)
    author=Column(String,nullable=False)
    available_copies=Column(Integer,nullable=False)
    category=Column(String,nullable=False)
    borrow=relationship("Borrow",back_populates="book")