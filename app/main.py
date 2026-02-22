from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, products, inventory
from app.routes import movements
from fastapi.middleware.cors import CORSMiddleware
from app.database import SessionLocal
from app.models.warehouse import Warehouse
from app.routes import reports

app = FastAPI()
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(inventory.router)
app.include_router(movements.router)
app.include_router(reports.router)
@app.get("/")
def root():
    return {"message": "Servidor iniciado"}
@app.on_event("startup")
def create_default_warehouses():
    db = SessionLocal()

    if db.query(Warehouse).count() == 0:
        db.add(Warehouse(name="Warehouse A", city="Bogotá"))
        db.add(Warehouse(name="Warehouse B", city="Medellín"))
        db.commit()

    db.close()
