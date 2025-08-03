from pydantic import BaseModel, validator

class BookBase(BaseModel):
    title: str
    author: str
    price: float
    in_stock: bool

    @validator('title', 'author')
    def must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Field cannot be empty")
        return v

    @validator('price')
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError("Price must be positive")
        return v

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    pass

class BookOut(BookBase):
    id: int

    class Config:
        orm_mode = True
