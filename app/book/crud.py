from sqlalchemy.orm import Session
from app.book import schema,models
from sqlalchemy.dialects.postgresql import UUID
from fastapi import HTTPException
from sqlalchemy import select

async def create_book(data:schema.BookCreate,db:Session):
 try:
    new_book=models.Book(**data.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    print(new_book)
    return  new_book
 except Exception:
    raise HTTPException(status_code=404,detail='Something went wrong')

async def get_book(db:Session):
    try:
     data=  db.query(models.Book).all()
     return data
    except Exception:
       raise HTTPException(status_code=401,detail='Something wrong with the search')

async def get_Specific_book(id:UUID,db:Session):
    book=db.query(models.Book).where(models.Book.id==id).first()
    return book

async def delete_book(id:UUID,db:Session):
    data=db.query(models.Book).where(models.Book.id==id).first()
    db.delete(data)
    db.commit()
    return data

async def get_book_name(name:str,db:Session):
    try:
     result=db.scalars(select(models.Book).where(models.Book.titile.ilike(f"%{name}%"))).all()
     return result
    except Exception:
       raise HTTPException(status_code=400,detail=str(Exception.mro))