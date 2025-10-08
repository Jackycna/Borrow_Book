from app.database.database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
import uuid
from sqlalchemy.dialects.postgresql import UUID
class User(Base):
    __tablename__="Users"
    id=Column(UUID(as_uuid=True),default=uuid.uuid4,primary_key=True)
    name=Column(String,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    borrow=relationship("Borrow",back_populates='user')