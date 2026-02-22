from pydantic import BaseModel, Field

class StockUpdate(BaseModel):
    warehouse_id: int
    quantity: int = Field(..., gt=0)
    type: str  # IN or OUT