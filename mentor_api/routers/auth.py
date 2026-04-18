from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.student import Student
from schemas.student import StudentCreate
from auth.hash import hash_password
from auth.hash import verify_password
from auth.jwt import create_access_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@router.post("/register")
def register(data: StudentCreate, db: Session = Depends(get_db)):
    hashed_pw = hash_password(data.password)

    user = Student(
        nama=data.nama,
        email=data.email,
        password=hashed_pw
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "Register berhasil"}

from fastapi import HTTPException

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):

    user = db.query(Student).filter(Student.email == email).first()

    if not user:
        raise HTTPException(status_code=404, detail="User tidak ditemukan")

    try:
        valid = verify_password(password, user.password)
    except:
        valid = password == user.password

    if not valid:
        raise HTTPException(status_code=401, detail="Password salah")

    token = create_access_token({"sub": user.email})

    return {"access_token": token}