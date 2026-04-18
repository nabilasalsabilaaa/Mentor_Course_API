from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String)
    email = Column(String)
    password = Column(String)