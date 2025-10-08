from fastapi import APIRouter,Depends
from app.borrow.schema import CreateBorrow,ResponseBorrow
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.borrow.crud import borrowbook,get_borrow_list,get_borrow_by_name
from typing import List



borrowrouter=APIRouter(prefix='/borrow',tags=['Borrow'])

@borrowrouter.post('/addborrows',response_model=ResponseBorrow)
async def getborrow(data:CreateBorrow,db:Session=Depends(get_db)):
    return await borrowbook(db,data)

@borrowrouter.get('/allborrows',response_model=List[ResponseBorrow])
async def get_all_borrow(db:Session=Depends(get_db)):
    return await get_borrow_list(db)    

@borrowrouter.get('/getuserborrows',response_model=List[ResponseBorrow])
async def getuserborrow(name:str,db:Session=Depends(get_db)):
    return await get_borrow_by_name(name,db)