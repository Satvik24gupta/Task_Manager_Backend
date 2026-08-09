
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.config import Database_url

db_urls = Database_url
engine = create_engine(db_urls) # This will tell, which DB(PostGRES, MySQL, etc) and (Username, Password)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()