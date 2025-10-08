from fastapi import APIRouter,Depends
from app.User.schema import ResponseUser,CreateUser
from app.database.database import get_db
from typing import List
from sqlalchemy.orm import Session
from app.User.crud import create_user,get_user

userrouter=APIRouter(prefix='/user',tags=['User'])

@userrouter.post('/createUser',response_model=ResponseUser)
async def create(data:CreateUser,db:Session=Depends(get_db)):
    return await create_user(data,db)

@userrouter.get('/getuser',response_model=List[ResponseUser])
async def getUser(db:Session=Depends(get_db)):
    return await get_user(db)