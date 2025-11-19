from database import Base
from sqlalchemy import Column, Integer, String, Date, Float
class StudentRecord(Base):
    __tablename__ = "student_records"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(50), nullable=False)
    father_name = Column(String(50), nullable=False)
    mother_name = Column(String(50), nullable=False)
    date_of_birth = Column(Date, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)
    blood_group = Column(String(5), nullable=True)
    class_name = Column(Integer, nullable=False)
    section = Column(String(5), nullable=False)
    roll_number = Column(Integer, unique=True, index=True, nullable=False)
    record_date = Column(Date, nullable=False)
    address = Column(String(200), nullable=False)
    city = Column(String(50), nullable=False)
    state = Column(String(50), nullable=False)
    pin_code = Column(Integer, nullable=False)
    phone_number = Column(String(15), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    profile_image= Column(String(200), nullable=True) 