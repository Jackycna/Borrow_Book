from app.borrow.models import Borrow
from app.borrow.schema import CreateBorrow,ResponseBorrow
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.User.models import User

async def borrowbook(db:Session,data:CreateBorrow):
    new_borrow=Borrow(**data.model_dump())
    db.add(new_borrow)
    db.commit()
    db.refresh(new_borrow)
    return new_borrow

async def get_borrow_list(db:Session):
    return db.query(Borrow).all()

async def get_borrow_by_name(name:str,db:Session):
    result=db.scalars(select(Borrow).join(Borrow.user).where(User.name.ilike(f"%{name}%"))).all()
    print(result)
    return result 