from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import models
from schemas import TripCreate, TripResponse

router = APIRouter(prefix="/trips", tags=["Trips"])

@router.post("/", response_model=TripResponse, status_code=201)
def create_trip(trip: TripCreate, db: Session = Depends(get_db)):
    fare_split = round(trip.estimated_fare / (trip.seats_available + 1), 2)
    db_trip = models.Trip(**trip.model_dump(), fare_per_person=fare_split)
    db.add(db_trip)
    db.commit()
    db.refresh(db_trip)
    return db_trip

@router.get("/", response_model=list[TripResponse])
def list_trips(destination: str | None = None, db: Session = Depends(get_db)):
    query = db.query(models.Trip)
    if destination:
        query = query.filter(models.Trip.destination.ilike(f"%{destination}%"))
    return query.all()

@router.patch("/{trip_id}/book", response_model=TripResponse)
def book_seat(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    if trip.seats_available <= 0:
        raise HTTPException(status_code=400, detail="No seats left")
    trip.seats_available -= 1
    db.commit()
    db.refresh(trip)
    return trip

@router.delete("/{trip_id}", status_code=204)
def delete_trip(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    db.delete(trip)
    db.commit()