from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import ShipmentUpdate
from services import update_shipment_service

app = FastAPI()

@app.put("/shipment/{shipment_id}")
def update_shipment(
    shipment_id: int,
    shipment_update: ShipmentUpdate,
    db: Session = Depends(get_db)
):
    return update_shipment_service(db=db, shipment_id=shipment_id, shipment_update=shipment_update)
