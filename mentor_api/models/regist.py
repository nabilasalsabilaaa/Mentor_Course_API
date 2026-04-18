from sqlalchemy import Column, Integer, ForeignKey, Float
from database import Base

class Regist(Base):
    __tablename__ = "regist"

    id = Column(Integer, primary_key=True, index=True)
    id_student = Column(Integer, ForeignKey("student.id"))
    id_course = Column(Integer, ForeignKey("course.id"))
    progress = Column(Float, default=0.0)