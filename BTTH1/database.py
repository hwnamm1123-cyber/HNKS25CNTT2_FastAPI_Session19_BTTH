from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from typing import Annotated

URL_DATABASE = "mysql+pymysql://root:12345678@127.0.0.1:3306/track_db"

engine = create_engine(URL_DATABASE)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def create_data_base():
    Base.metadata.create_all(bind= engine)        
        
database = Annotated[Session, Depends(get_db)]
