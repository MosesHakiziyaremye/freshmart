
from sqlalchemy import Column, Float, Integer, String

from .database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(120), nullable=False, index=True)

    sku = Column(String(40), unique=True, nullable=False, index=True)

    price = Column(Float, nullable=False)

    quantity = Column(Integer, nullable=False, default=0)
