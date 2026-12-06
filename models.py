from sqlalchemy import Column, Integer, String, Float
from database import Base

class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    seats_available = Column(Integer, nullable=False)
    estimated_fare = Column(Float, nullable=False)
    fare_per_person = Column(Float, nullable=False)