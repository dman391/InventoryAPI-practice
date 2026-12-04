from pydantic import BaseModel, Field, StrictInt
from enum import StrEnum
from typing import Literal
from datetime import datetime

class StockMovement(StrEnum):
    movemnt_type = Literal["IN", "OUT"]


class BaseStockMovement(BaseModel):
    quantity : StrictInt = Field(gt = 0)
    reason : str | None = Field(default = None, max_length=255)
    movement_type : StockMovement 


class StockMovementCreate(BaseStockMovement):
    pass

class StockMovementResponse(BaseStockMovement):
    id : int
    product_id : int
    created_at = datetime 

class StockOperationResponse(BaseModel):
    movement : StockMovementResponse
    quantity_before : int = Field(ge = 0)
    quantity_after : int = Field(ge = 0)

    