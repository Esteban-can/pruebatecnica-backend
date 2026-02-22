from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.movement import StockMovement
from app.dependencies import get_current_user

router = APIRouter(prefix="/api/movements", tags=["Movements"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{product_id}")
def get_movements(
    product_id: int,
    warehouse_id: int | None = Query(default=None),
    page: int = 1,
    size: int = 10,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(StockMovement).filter(
        StockMovement.product_id == product_id
    )

    if warehouse_id:
        query = query.filter(
            StockMovement.warehouse_id == warehouse_id
        )

    offset = (page - 1) * size

    movements = (
        query.order_by(StockMovement.timestamp.desc())
        .offset(offset)
        .limit(size)
        .all()
    )

    return movements