from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:Temp-12345678910@localhost:5432/mytasksdb"

engine = create_engine(
    DATABASE_URL,
    echo=False,          # ❌ SQL logs OFF (production)
    pool_pre_ping=True, # ✅ handles stale DB connections
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

