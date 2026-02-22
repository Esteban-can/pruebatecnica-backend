from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from collections import defaultdict

from app.database import SessionLocal
from app.models.movement import StockMovement
from app.dependencies import get_current_user

router = APIRouter(prefix="/api/reports")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/stock-trend/{product_id}")
def stock_trend(
    product_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    movements = (
        db.query(StockMovement)
        .filter(StockMovement.product_id == product_id)
        .order_by(StockMovement.timestamp)
        .all()
    )

    daily_changes = defaultdict(int)

    for m in movements:
        date_str = m.timestamp.date().isoformat()

        if m.type == "IN":
            daily_changes[date_str] += m.quantity
        else:
            daily_changes[date_str] -= m.quantity

    cumulative = 0
    result = []

    for date in sorted(daily_changes.keys()):
        cumulative += daily_changes[date]
        result.append({
            "date": date,
            "stock": cumulative
        })

    return result