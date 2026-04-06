from pydantic import BaseModel, Field
from typing import Optional, List

class TrainBase(BaseModel):
    train_number: str
    train_name: str
    type: Optional[str] = None
    current_station: str
    current_station_name: str
    current_lat: float
    current_lng: float
    next_station: Optional[str] = None
    next_station_name: Optional[str] = None
    next_lat: Optional[float] = None
    next_lng: Optional[float] = None
    current_day: int = 1
    departure_minutes: int = 0
    next_arrival_minutes: Optional[int] = None
    curr_distance: float = 0
    next_distance: Optional[float] = None

class Train(TrainBase):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True

class TrainBrief(BaseModel):
    train_number: str
    train_name: str
    current_lat: float
    current_lng: float
    type: Optional[str] = None
