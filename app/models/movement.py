from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class StockMovement(Base):
    __tablename__ = "movements"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer)
    warehouse_id = Column(Integer)
    quantity = Column(Integer)
    type = Column(String)  # IN or OUT
    timestamp = Column(DateTime, default=datetime.utcnow)
    performed_by = Column(String)