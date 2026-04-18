from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Course(Base):
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, index=True)
    nama_course = Column(String)
    deskripsi = Column(String)
    id_mentor = Column(Integer, ForeignKey("mentor.id"))

    mentor = relationship("Mentor", back_populates="courses")