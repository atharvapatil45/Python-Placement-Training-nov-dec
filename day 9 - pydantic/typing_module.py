from pydantic import BaseModel, EmailStr #, EmailStr
from typing import Optional

class User(BaseModel):
  age: int
  email: EmailStr
  is_active: bool = True
  nickname: Optional[str] = None


# Pydantic automatically validates and converts data
user_data = {
    "age": "25",  # String gets converted to int
    "email": "john@example.com",
    "is_active": "true"  # String gets converted to bool
}

user = User(**user_data)
print(user.age)  # 25 (as integer)
print(user.model_dump())  # Clean dictionary output