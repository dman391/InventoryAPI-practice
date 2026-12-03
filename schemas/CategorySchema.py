from pydantic import BaseModel, Field, ConfigDict

class CategoryBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name : str = Field(..., min_length=1, max_length=100)
    description : str | None = Field(default=None) 

class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    name: str | None = Field(default=None, min_length=1, max_length=100)

class CategoryResponse(CategoryBase):
    id : int