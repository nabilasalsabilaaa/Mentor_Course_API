from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.course import Course
from schemas.course import CourseCreate, CourseResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# Create 
@router.post("/course", response_model=CourseResponse)
def create_course(data: CourseCreate, db: Session = Depends(get_db)):
    course = Course(**data.dict())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course

# Get all
@router.get("/course", response_model=list[CourseResponse])
def get_all_course(db: Session = Depends(get_db)):
    return db.query(Course).all()

# Get by id
@router.get("/course/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

# 
