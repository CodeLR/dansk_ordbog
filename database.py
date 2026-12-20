from sqlalchemy.orm import sessionmaker,DeclarativeBase,Session
from dotenv import load_dotenv
import os
from sqlalchemy import create_engine


load_dotenv()

DATABASES_URL=os.getenv("DATABASE_URL")

class Base(DeclarativeBase):
    pass

engine=create_engine(DATABASES_URL,echo=True)
if not DATABASES_URL:
    raise ValueError("DATABASE_URL is not set")

SessionFactory=sessionmaker(
    bind=engine,
    class_=Session,
    expire_on_commit=False
)




