from sqlalchemy import (
    Column,
    String,
    Text,
    Float,
    Boolean,
    ForeignKey,
    Integer
)
from sqlalchemy.orm import relationship

from .base import BaseModel


class Product(BaseModel):
    __tablename__ = "products"

    name = Column(
        String(100),
        nullable=False,
        index=True
    )

    description = Column(
        Text,
        nullable=True
    )

    price = Column(
        Float,
        nullable=False
    )

    sku = Column(
        String(50),
        nullable=False,
        unique=True
    )

    stock = Column(
        Integer,
        nullable=False,
        default=0
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )

    category_id = Column(
        ForeignKey("categories.id"),
        nullable=False
    )

    category = relationship(
        "Category",
        back_populates="products"
    )

    def __repr__(self):
        return f"<Product(name={self.name!r}, sku={self.sku!r})>"
