from pydantic import BaseModel

class CourseBase(BaseModel):
    nama_course: str
    deskripsi: str
    id_mentor: int

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: int

    class Config:
        orm_mode = True