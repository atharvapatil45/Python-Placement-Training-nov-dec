from pydantic import BaseModel


class StudentCreate(BaseModel):
    FirstName: str
    Email: str
    Course: str


class StudentResponse(StudentCreate):
    StudentID: int

    class ConfigDict:
        from_attributes = True