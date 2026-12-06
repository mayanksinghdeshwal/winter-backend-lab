from pydantic import BaseModel, Field, ConfigDict

class TripCreate(BaseModel):
    origin: str = Field(..., min_length=2, max_length=50, example="PEC Sector 12")
    destination: str = Field(..., min_length=2, max_length=50, example="Chandigarh Airport")
    seats_available: int = Field(..., ge=1, le=6, example=3)
    estimated_fare: float = Field(..., gt=0, example=450.0)

class TripResponse(TripCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    fare_per_person: float