from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine


engine=create_engine('postgresql://postgres:jackycna@localhost:7598/first')

session=sessionmaker(autoflush=True,expire_on_commit=False,bind=engine)
Base=declarative_base()
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()