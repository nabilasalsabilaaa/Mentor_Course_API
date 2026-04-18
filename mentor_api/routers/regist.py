from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.regist import Regist
from models.student import Student
from models.course import Course
from auth.depd import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@router.post("/daftar")
def daftar_course(
    id_course: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    # ambil user dari token
    email = user.get("sub")

    student = db.query(Student).filter(Student.email == email).first()

    # 🔥 INI YANG LO MAU
    if not student:
        raise HTTPException(status_code=403, detail="User belum terdaftar")

    course = db.query(Course).filter(Course.id == id_course).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course tidak ditemukan")

    existing = db.query(Regist).filter(
        Regist.id_student == student.id,
        Regist.id_course == id_course
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Sudah terdaftar")

    data = Regist(
        id_student=student.id,
        id_course=id_course,
        progress=0.0
    )

    db.add(data)
    db.commit()

    return {"message": "Berhasil daftar"}