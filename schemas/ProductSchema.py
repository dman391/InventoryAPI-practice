from pydantic import BaseModel, Field, ConfigDict, field_validator
from decimal import Decimal
from datetime import datetime
from CategorySchema import CategoryResponse
from SupplierSchema import SupplierResponse




class ProductBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    sku : str = Field(..., min_length=1, max_length=50) 
    name : str = Field(..., min_length=1, max_length=100)
    description : str | None = Field(default=None) 
    price : Decimal = Field(ge = 0, max_digits=12,decimal_places=2)
    reorder_level : int = Field(ge = 0.0, default= 5)
    category_id : int = Field(ge = 0)
    supplier_id : int = Field(ge = 0)

    @field_validator("sku", mode="before")
    @classmethod
    def uppercase_sku(cls, value):
        if isinstance(value, str):
            return value.upper()
        return value

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    sku : str | None = Field(..., min_length=1, max_length=50) 
    name : str | None = Field(..., min_length=1, max_length=100)
    description : str | None = Field(default=None) 
    price : Decimal | None = Field(ge = 0, max_digits=12,decimal_places=2)
    reorder_level : int | None = Field(ge = 0.0, default= 5)
    category_id : int | None = Field(ge = 0)
    supplier_id : int | None = Field(ge = 0)

class ProductResponse(ProductBase):

    id: int
    quantity: int
    created_at: datetime

class ProductDetailResponse(ProductResponse):

    category: CategoryResponse
    supplier: SupplierResponse