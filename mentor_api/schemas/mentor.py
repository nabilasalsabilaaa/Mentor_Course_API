from pydantic import BaseModel

class MentorBase(BaseModel):
    nama: str
    email: str
    password: str
    spesialisasi: str

class MentorCreate(MentorBase):
    pass

class MentorResponse(MentorBase):
    id: int

    class Config:
        orm_mode = True