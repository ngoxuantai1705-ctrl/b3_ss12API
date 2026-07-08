from sqlalchemy import create_engine  # Thay đổi ở đây
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DB_URL = 'mysql+pymysql://root:Tai@2007@localhost:3306/shipment_db'

# Sử dụng create_engine để kết nối thực tế tới MySQL
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
