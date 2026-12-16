
from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):

    name: str = Field(min_length=1, max_length=120)

    sku: str = Field(min_length=1, max_length=40)

    price: float = Field(ge=0)

    quantity: int = Field(ge=0)


class ProductOut(ProductCreate):

    id: int

    model_config = ConfigDict(from_attributes=True)
