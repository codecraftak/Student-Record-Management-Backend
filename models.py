from pydantic import BaseModel
from datetime import date

class StudentCreate(BaseModel):
    full_name: str
    father_name: str
    mother_name: str
    date_of_birth: date
    age: int
    gender: str
    blood_group: str | None = None
    class_name: int
    section: str
    roll_number: int
    record_date: date
    address: str
    city: str
    state: str
    pin_code: int
    phone_number: str
    email: str

    class Config:
        from_attributes = True
