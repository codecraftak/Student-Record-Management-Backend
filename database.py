from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

db_url="mysql+pymysql://root:password@localhost:3306/stu_record"

engine=create_engine(db_url,echo=True)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

# try:
#     # Try to connect to database
#     with engine.connect() as connection:
#         print("✅ Database connected successfully!")
# except Exception as e:
#     print("❌ Database connection failed!")
#     print("Error:", e)
