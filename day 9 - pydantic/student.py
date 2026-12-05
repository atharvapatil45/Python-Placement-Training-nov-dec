# from pydantic import BaseModel, EmailStr, Field

# # pip install 'pydantic[email]'
# class StudentRegistration(BaseModel):
#     name: str = Field(min_length=3, max_length=30)
#     email: EmailStr
#     age: int = Field(gt=18)


# student = StudentRegistration(name="Aarav", email="aarav@example.com", age=17)
# print(student.model_dump())



from pydantic import BaseModel, EmailStr, Field, ValidationError

# pip install 'pydantic[email]'
class StudentRegistration(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(gt=18)


try:
    student = StudentRegistration(
        name=input("Enter name: ").strip(),
        email=input("Enter email: ").strip(),
        age=int(input("Enter age: ").strip()),
    )
    print(student.model_dump())
except ValueError:
    print("Age must be a valid number.")
except ValidationError as e:
    print(e)