from fastapi import FastAPI,Depends, File, UploadFile, Form, HTTPException
from sqlalchemy.orm import Session
import database_models
from database import engine, SessionLocal
from models import StudentCreate
from fastapi.staticfiles import StaticFiles
import os
import shutil
from datetime import date, datetime

from fastapi.middleware.cors import CORSMiddleware;

#create table if not exists
database_models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Record Management API")

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

# folder for storing profile images
UPLOAD_DIR="uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Mount uploads folder for static access
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

#dependency :get db session
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
    
# create table
@app.post("/add_student")
async def add_student(
    full_name: str = Form(...),
    father_name: str = Form(...),
    mother_name: str = Form(...),
    date_of_birth: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    blood_group: str = Form(None),
    class_name: int = Form(...),
    section: str = Form(...),
    roll_number: int = Form(...),
    record_date: str = Form(...),
    address: str = Form(...),
    city: str = Form(...),
    state: str = Form(...),
    pin_code: int = Form(...),
    phone_number: str = Form(...),
    email: str = Form(...),
    profile_image: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    try:
        date_of_birth=datetime.strptime(date_of_birth, "%Y-%m-%d").date()
        record_date=datetime.strptime(record_date, "%Y-%m-%d").date()

        # Save profile image if provided
        image_path=None
        if profile_image:
            file_path=os.path.join(UPLOAD_DIR, profile_image.filename)
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(profile_image.file, buffer)
            image_path=f"/uploads/{profile_image.filename}"
    
    # Create student record
        db_student=database_models.StudentRecord(
            full_name=full_name,
            father_name=father_name,
            mother_name=mother_name,
            date_of_birth=date_of_birth,
            age=age,
            gender=gender,
            blood_group=blood_group,
            class_name=class_name,
            section=section,
            roll_number=roll_number,
            record_date=record_date,
            address=address,
            city=city,
            state=state,
            pin_code=pin_code,
            phone_number=phone_number,
            email=email,
            profile_image=image_path

        )

        db.add(db_student)
        db.commit()
        db.refresh(db_student)

        return {
            "message":"Student record added successfully",
            "student":
            {
                "id":db_student.id,
                "full_name":db_student.full_name,
                "father_name":db_student.father_name,
                "mother_name":db_student.mother_name,
                "date_of_birth":db_student.date_of_birth,
                "age":db_student.age,
                "gender":db_student.gender,
                "blood_group":db_student.blood_group,
                "class_name":db_student.class_name,
                "section":db_student.section,
                "roll_number":db_student.roll_number,
                "record_date":db_student.record_date,
                "address":db_student.address,
                "city":db_student.city,
                "state":db_student.state,
                "pin_code":db_student.pin_code,
                "phone_number":db_student.phone_number,
                "email":db_student.email,
                "profile_image":db_student.profile_image
            }
        }  

    except Exception as e:
        db.rollback()
        return {"error":"Failed to add student record", "details": str(e)} 

# update student record
@app.post("/update_student/{student_id}")
async def update_student(
    student_id: int,
    full_name: str = Form(None),
    father_name: str = Form(None),
    mother_name: str = Form(None),
    date_of_birth: str = Form(None),
    age: int = Form(None),
    gender: str = Form(None),
    blood_group: str = Form(None),
    class_name: int = Form(None),
    section: str = Form(None),
    roll_number: int = Form(None),
    record_date: str = Form(None),
    address: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    pin_code: int = Form(None),
    phone_number: str = Form(None),
    email: str = Form(None),
    profile_image: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    student=db.query(database_models.StudentRecord).filter(database_models.StudentRecord.id==student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="student not found")

    if profile_image:
        file_path=os.path.join(UPLOAD_DIR, profile_image.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(profile_image.file,buffer)
        student.profile_image= f"/uploads/{profile_image.filename}"

    if date_of_birth:
        student.date_of_birth=datetime.strptime(date_of_birth, "%Y-%m-%d").date()
    if record_date:
        student.record_date=datetime.strptime(record_date, "%Y-%m-%d").date()

    # update all fields if provided
    student.full_name = full_name
    student.father_name = father_name
    student.mother_name = mother_name
    student.date_of_birth = date_of_birth
    student.age = age
    student.gender = gender
    student.blood_group = blood_group
    student.class_name = class_name
    student.section = section
    student.roll_number = roll_number
    student.record_date = record_date
    student.address = address
    student.city = city
    student.state = state
    student.pin_code = pin_code
    student.phone_number = phone_number
    student.email = email
    
    db.commit()
    db.refresh(student)
    return {"message":"Student record updated successfully", "student":student}

    # delete student record
@app.delete("/students/{student_id}")
def delete_student(student_id:int, db:Session=Depends(get_db)):
    student=db.query(database_models.StudentRecord).filter(database_models.StudentRecord.id==student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    db.delete(student)
    db.commit()
    return {"message":"Student record deleted successfully"}

@app.get("/get_all_students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(database_models.StudentRecord).all()
    result = []
    for s in students:
        result.append({
            "id": s.id,
            "full_name": s.full_name,
            "father_name": s.father_name,
            "mother_name": s.mother_name,
            "class_name": s.class_name,
            "section": s.section,
            "roll_number": s.roll_number,
            "date_of_birth": s.date_of_birth,
            "age": s.age,
            "gender": s.gender,
            "blood_group": s.blood_group,
            "record_date": s.record_date,
            "address": s.address,
            "city": s.city,
            "state": s.state,
            "pin_code": s.pin_code,
            "phone_number": s.phone_number,
            "email": s.email,
            "profile_image": s.profile_image
        })
    return result


