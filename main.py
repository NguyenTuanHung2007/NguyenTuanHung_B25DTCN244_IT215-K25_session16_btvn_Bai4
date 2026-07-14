from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import schemas, services, models

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/enrollments", response_model=schemas.EnrollmentResponse, status_code=201)
def enroll_student(enrollment_data: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return services.create_enrollment_service(db, enrollment_data)

@app.get("/students/{student_id}/courses", response_model=schemas.StudentCoursesResponse)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    return services.get_student_courses_service(db, student_id)