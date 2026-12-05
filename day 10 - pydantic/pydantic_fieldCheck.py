from pydantic import BaseModel, EmailStr, Field
#install pip install 'pydantic[email]' first
class Product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, lt=100,description="Must be greater than zero")
    contact_email: EmailStr


item = Product(title="Laptop", price=99.56, contact_email="sales@example.com")