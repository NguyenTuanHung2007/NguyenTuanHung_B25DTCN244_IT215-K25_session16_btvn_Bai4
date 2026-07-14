from pydantic import BaseModel
from datetime import datetime
from typing import List

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True

class CourseInfo(BaseModel):
    id: int
    name: str

class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseInfo]

    class Config:
        from_attributes = True