from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class Mentor(Base):
    __tablename__ = "mentor"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String)
    email = Column(String)
    password = Column(String)
    spesialisasi = Column(String)
    
    courses = relationship("Course", back_populates="mentor")
    
