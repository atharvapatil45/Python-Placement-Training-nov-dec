from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

user = User(id="101", name="Atharv")
print(user.id)
print(user.is_active)

try:
    User(id="abc", name="Red")
except ValidationError as e:
    print(e)