import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

database_url = os.getenv("SQLALCHEMY_DATABASE_URL") or os.getenv("SQLAlCHEMY_DATABASE_URL")
if not database_url:
    raise RuntimeError("SQLALCHEMY_DATABASE_URL cấu hình lỗi")

engine = create_engine(database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
