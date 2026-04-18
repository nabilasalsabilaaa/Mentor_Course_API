from pydantic import BaseModel

class StudentBase(BaseModel):
    nama: str
    email: str
    password: str

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int

    class Config:
        orm_mode = True