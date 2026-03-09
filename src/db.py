from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./test.db"  # Update this with your actual database URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def execute_query(query, params=None):
    db = next(get_db())
    result = db.execute(query, params) if params else db.execute(query)
    db.commit()
    return result

def fetch_all(query, params=None):
    db = next(get_db())
    result = db.execute(query, params) if params else db.execute(query)
    return result.fetchall()

def fetch_one(query, params=None):
    db = next(get_db())
    result = db.execute(query, params) if params else db.execute(query)
    return result.fetchone()