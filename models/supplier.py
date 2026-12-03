from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import CheckConstraint, String

class Supplier(Base):

    __tablename__ = "suppliers"
    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(100), nullable=False)
    email : Mapped[str] = mapped_column(String(225), nullable=False, unique=True)
    phone : Mapped[str | None] = mapped_column(String(30))
    products_supplied: Mapped[list["Product"]] = relationship(
    back_populates="supplier")
    __table_args__ = (CheckConstraint("length(trim(name)) > 0"),)