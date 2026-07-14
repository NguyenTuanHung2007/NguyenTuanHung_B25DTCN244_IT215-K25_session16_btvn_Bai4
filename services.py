from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import Student, Course, Enrollment
from schemas import EnrollmentCreate

def create_enrollment_service(db: Session, enrollment_data: EnrollmentCreate):
    student = db.query(Student).filter(Student.id == enrollment_data.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
    if student.status != "ACTIVE":
        raise HTTPException(status_code=400, detail="Sinh viên không hoạt động")

    course = db.query(Course).filter(Course.id == enrollment_data.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Khóa học không tồn tại")
    if course.status != "OPEN":
        raise HTTPException(status_code=400, detail="Khóa học đã đóng")

    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment_data.student_id,
        Enrollment.course_id == enrollment_data.course_id
    ).first()
    if existing_enrollment:
        raise HTTPException(status_code=400, detail="Sinh viên đã đăng ký khóa học này")

    current_enrolled = db.query(Enrollment).filter(Enrollment.course_id == enrollment_data.course_id).count()
    if current_enrolled >= course.max_students:
        raise HTTPException(status_code=400, detail="Khóa học đã đầy")

    new_enrollment = Enrollment(
        student_id=enrollment_data.student_id,
        course_id=enrollment_data.course_id
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment

def get_student_courses_service(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Sinh viên không tồn tại")
    
    enrollments = db.query(Enrollment).filter(Enrollment.student_id == student_id).all()
    courses = []
    for en in enrollments:
        course_info = db.query(Course).filter(Course.id == en.course_id).first()
        courses.append({"id": course_info.id, "name": course_info.name})
    
    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses
    }