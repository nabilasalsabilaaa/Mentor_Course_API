from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.mentor import Mentor
from schemas.mentor import MentorCreate, MentorResponse

router = APIRouter()

# dependency DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# Create mentor
@router.post("/mentor", response_model=MentorResponse)
def create_mentor(data: MentorCreate, db: Session = Depends(get_db)):
    mentor = Mentor(**data.dict())
    db.add(mentor)
    db.commit()
    db.refresh(mentor)
    return mentor

# Read all
@router.get("/mentor", response_model=list[MentorResponse])
def get_all_mentor(db: Session = Depends(get_db)):
    return db.query(Mentor).all()

# Read by ID
@router.get("/mentor/{mentor_id}", response_model=MentorResponse)
def get_mentor(mentor_id: int, db: Session = Depends(get_db)):
    mentor = db.query(Mentor).filter(Mentor.id == mentor_id).first()
    if not mentor:
        raise HTTPException(status_code=404, detail="Mentor not found")
    return mentor

#  Update
@router.put("/mentor/{mentor_id}", response_model=MentorResponse)
def update_mentor(mentor_id: int, data: MentorCreate, db: Session = Depends(get_db)):
    mentor = db.query(Mentor).filter(Mentor.id == mentor_id).first()
    if not mentor:
        raise HTTPException(status_code=404, detail="Mentor not found")

    for key, value in data.dict().items():
        setattr(mentor, key, value)

    db.commit()
    db.refresh(mentor)
    return mentor

# Delete
@router.delete("/mentor/{mentor_id}")
def delete_mentor(mentor_id: int, db: Session = Depends(get_db)):
    mentor = db.query(Mentor).filter(Mentor.id == mentor_id).first()
    if not mentor:
        raise HTTPException(status_code=404, detail="Mentor not found")

    db.delete(mentor)
    db.commit()
    return {"message": "Mentor deleted"}