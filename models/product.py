from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import CheckConstraint, String, Text, Integer, Numeric, ForeignKey, DateTime, func
from datetime import datetime
from decimal import Decimal
from models import Category

class Product(Base):
    
    __tablename__ = "products"
    id : Mapped[int] = mapped_column(primary_key=True) 
    sku : Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    name : Mapped[str] = mapped_column(String(100), nullable=False)
    description : Mapped[str] = mapped_column(Text)
    price : Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    quantity : Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    reorder_level : Mapped[int] = mapped_column(Integer, nullable=False, default = 5)
    category_id : Mapped[int] = mapped_column(Integer, ForeignKey('categories.id'))
    supplier_id : Mapped[int] = mapped_column(Integer, ForeignKey('suppliers.id'))
    created_at : Mapped[datetime] = mapped_column(DateTime,default = func.now())
    product_category : Mapped["Category"] = relationship(back_populates="products")
    supplier: Mapped["Supplier"] = relationship(back_populates="products_supplied")
    product_movements : Mapped[list["Stock_movement"]] = relationship(back_populates="moved_product")

    __table_args__ = (CheckConstraint("length(trim(sku))>0"),
                    CheckConstraint("length(trim(name))>0"),
                    CheckConstraint("price > 0"),
                    CheckConstraint("quantity >= 0"),
                    CheckConstraint("reorder_level >= 0")
    )