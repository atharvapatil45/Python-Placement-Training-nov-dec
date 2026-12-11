from sqlalchemy import Column, Integer, String
from database import Base


class Student(Base):
    __tablename__ = "students"

    StudentID = Column(Integer, primary_key=True)
    FirstName = Column(String(50))
    Email = Column(String(50), unique=True)
    Course = Column(String(50))