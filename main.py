import uvicorn
from app.book.router import bookrouter
from fastapi import FastAPI
from app.User.router import userrouter
from app.borrow.router import borrowrouter
from app.database.database import Base,engine
app=FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(bookrouter)
app.include_router(userrouter)
app.include_router(borrowrouter)
@app.get('/')
async def initial():
  return {'hello'}


if __name__=='__main__':
    
    uvicorn.run('main:app',host="127.0.0.1",port=8000,reload=True)

