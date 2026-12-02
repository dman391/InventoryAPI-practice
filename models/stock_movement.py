from database import Base
from sqlalchemy.orm import Mapped, mapped_column
from enum import Enum
from datetime import datetime
from sqlalchemy import ForeignKey, Integer, DateTime, String, CheckConstraint, Enum as SQLEnum, func


class MovementType(str, Enum):
    IN = "in"
    OUT = "out"




class StockMovement(Base):
    
    __tablename__ = "stock_movements"
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    product_id : Mapped[int] = mapped_column(Integer, ForeignKey("products.id"))
    movement_type : Mapped[MovementType] = mapped_column(SQLEnum(MovementType), nullable=False)
    quantity : Mapped[int] = mapped_column(Integer, nullable=False)
    reason : Mapped[str] = mapped_column(String(255))
    created_at : Mapped[datetime] = mapped_column(DateTime,default = func.now())

    __table_args__ = (
        CheckConstraint("quantity > 0"),
        
    )
