from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Text, CheckConstraint


class Category(Base):
   
    __tablename__ = "categories"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str | None] = mapped_column(unique = True)
    description : Mapped[str] = mapped_column(Text, default = None)
    products: Mapped[list["Product"]] = relationship(
        back_populates="product_category")



    __table_args__ = (
        CheckConstraint("length(trim(name)) > 0"),
    )


