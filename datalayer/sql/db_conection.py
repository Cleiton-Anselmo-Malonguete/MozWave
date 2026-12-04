from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL


#caminho = 'sqlite:///datalayer/sql/shop.db'
db = create_engine(DATABASE_URL, pool_pre_ping=True)




SessionLocal = sessionmaker(
    bind=db,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
    )



def get_session():
    session = SessionLocal()
    return session