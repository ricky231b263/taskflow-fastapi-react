from fastapi import FastAPI , Depends
from pydantic import BaseModel
from sqlalchemy import create_engine , Column , Integer , String
from sqlalchemy.orm import declarative_base , sessionmaker , Session
from fastapi import FastAPI , Depends , HTTPException

# --- DATABASE SETUP ----------
engine = create_engine("sqlite:///school.db", connect_args={"check_same_thread":False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)

Base.metadata.create_all(engine)


# ----- Pydantic model --------------

class Student(BaseModel):
    name: str
    age: int

# ----FastAPI ----------------------

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students")
def create_student(student : Student , db: Session = Depends(get_db)):
    new_student = StudentDB(name=student.name , age=student.age)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return db.query(StudentDB).all()

@app.put("/students{student_id}")
def update_student(student_id: int , student: Student , db: Session = Depends(get_db)):
    db_student = db.query(StudentDB).filter(StudentsDB.id == student_id).first()

    if db_student is None:
        raise HTTPException(status_code=404, detail= "Student not found")

    db_student.name = student.name
    db_student.age = student.age
    db.commit()
    db.refresh(db_student)
    return db_student

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = db.query(StudentDB).filter(StudentDB.id == student_id).first()

    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(db_student)
    db.commit()
    return {"message": "Student deleted"}