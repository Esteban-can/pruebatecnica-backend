from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.product import Product
from app.dependencies import get_current_user
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/products")

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)

class ProductUpdate(BaseModel):
        name: str | None = None
        price: float | None = None

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_product(data: ProductCreate,
                   user=Depends(get_current_user),
                   db: Session = Depends(get_db)):

    if user["role"] != "OWNER":
        raise HTTPException(status_code=403, detail="Only owner allowed")

    product = Product(name=data.name, price=data.price)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

@router.get("/")
def list_products(page: int = 1, size: int = 10,
                  db: Session = Depends(get_db)):

    offset = (page - 1) * size
    return db.query(Product).offset(offset).limit(size).all()
@router.delete("/{product_id}")
def delete_product(product_id: int,
                   user=Depends(get_current_user),
                   db: Session = Depends(get_db)):

    if user["role"] != "OWNER":
        raise HTTPException(status_code=403, detail="Only owner allowed")

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}
@router.put("/{product_id}")
def update_product(product_id: int,
                   data: ProductUpdate,
                   user=Depends(get_current_user),
                   db: Session = Depends(get_db)):

    if user["role"] != "OWNER":
        raise HTTPException(status_code=403, detail="Only owner allowed")

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if data.name is not None:
        product.name = data.name

    if data.price is not None:
        product.price = data.price

    db.commit()
    db.refresh(product)

    return product