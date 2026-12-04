from pydantic import BaseModel, Field, EmailStr, ConfigDict

class SupplierCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name : str = Field(..., min_length=1, max_length=100, strip_whitespace=True)
    email : EmailStr = Field(..., max_length=255)
    phone : str | None = Field(default=None, max_length=30)

class SupplierUpdate(BaseModel):
    name : str = Field(default=None, min_length=1, max_length=100, strip_whitespace=True)
    email : EmailStr | None = Field(default=None, max_length=255)
    phone : str | None = Field(default=None, max_length=30)
    
class SupplierResponse(BaseModel):
    id : int
    name : str = Field(..., min_length=1, max_length=100, strip_whitespace=True)
    email : EmailStr = Field(..., max_length=255)
    phone : str | None = Field(default=None, max_length=30)
    