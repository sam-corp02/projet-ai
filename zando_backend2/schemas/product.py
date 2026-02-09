from pydantic import BaseModel

class ProductOut(BaseModel):
    id: int
    name: str
    category: str
    price: float
    stock: int
