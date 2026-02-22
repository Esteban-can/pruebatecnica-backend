from sqlalchemy import column, Integer, String, Float, Column
from app.database import Base
class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable = False)
    price = Column(Float, nullable = False)
