from sqlalchemy.orm import Session
from app.User.models import User
from app.User.schema import CreateUser


async def create_user(data:CreateUser,db:Session):
    new_user=User(**data.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

async def get_user(db:Session):
    result=db.query(User)
    return result.all()