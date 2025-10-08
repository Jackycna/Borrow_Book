from fastapi import APIRouter,Depends
from app.book.crud import create_book,get_book,get_Specific_book,delete_book,get_book_name
from app.book import schema
from app.database.database import get_db
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
bookrouter=APIRouter(prefix='/book',tags=['Books'])

@bookrouter.post('/createbook',response_model=schema.BookResponse)
async def addbook(data:schema.BookCreate,db:Session=Depends(get_db)):
    return await create_book(data,db)

@bookrouter.get('/getallbook',response_model=List[schema.BookResponse])
async def get_all_book(db:Session=Depends(get_db)):
    return await get_book(db)

@bookrouter.delete('/deletebook',response_model=schema.BookResponse)
async def deletebook(id:UUID,db:Session=Depends(get_db)):
    return await delete_book(id,db)

@bookrouter.get('/specificbook',response_model=schema.BookResponse)
async def getspecificbook(id:UUID,db:Session=Depends(get_db)):
    return await get_Specific_book(id,db)


@bookrouter.get('/bookname',response_model=List[schema.BookResponse])
async def get_book_by_name(name:str,db:Session=Depends(get_db)):
    return await get_book_name(name,db)



