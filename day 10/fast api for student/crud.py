from sqlalchemy.orm import Session
import models
import schemas


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        FirstName=student.FirstName,
        Email=student.Email,
        Course=student.Course,
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session):
    return db.query(models.Student).all()


def get_student_by_id(db: Session, student_id: int):
    return (
        db.query(models.Student)
        .filter(models.Student.StudentID == student_id)
        .first()
    )


def update_student(
    db: Session,
    student_id: int,
    student: schemas.StudentCreate,
):
    db_student = (
        db.query(models.Student)
        .filter(models.Student.StudentID == student_id)
        .first()
    )

    if db_student:
        db_student.FirstName = student.FirstName
        db_student.Email = student.Email
        db_student.Course = student.Course
        db.commit()
        db.refresh(db_student)

    return db_student


def delete_student(db: Session, student_id: int):
    db_student = (
        db.query(models.Student)
        .filter(models.Student.StudentID == student_id)
        .first()
    )

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student