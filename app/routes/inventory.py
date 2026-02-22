from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.inventory import Inventory
from app.models.movement import StockMovement
from app.models.product import Product
from app.schemas.inventory_schema import StockUpdate
from app.dependencies import get_current_user

from app.models.warehouse import Warehouse


router = APIRouter(prefix="/api/inventory")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.get("/warehouses")
def list_warehouses(db: Session = Depends(get_db)):
    return db.query(Warehouse).all()
@router.put("/{product_id}")
def update_stock(product_id: int,
                 data: StockUpdate,
                 user=Depends(get_current_user),
                 db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    inventory = db.query(Inventory).filter(
        Inventory.product_id == product_id,
        Inventory.warehouse_id == data.warehouse_id
    ).first()

    if not inventory:
        inventory = Inventory(
            product_id=product_id,
            warehouse_id=data.warehouse_id,
            quantity=0
        )
        db.add(inventory)

    if data.type == "IN":
        inventory.quantity += data.quantity
    elif data.type == "OUT":
        if inventory.quantity < data.quantity:
            raise HTTPException(status_code=400, detail="Not enough stock")
        inventory.quantity -= data.quantity
    else:
        raise HTTPException(status_code=400, detail="Invalid movement type")

    movement = StockMovement(
        product_id=product_id,
        warehouse_id=data.warehouse_id,
        quantity=data.quantity,
        type=data.type,
        performed_by=user["sub"]
    )

    db.add(movement)
    db.commit()
    db.refresh(inventory)

    return {
        "product_id": product_id,
        "warehouse_id": data.warehouse_id,
        "new_quantity": inventory.quantity
    }
