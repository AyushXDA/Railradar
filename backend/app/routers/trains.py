from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional
from app.database import db
from app.schemas.train import Train, TrainBrief
from app.services.railradar import railradar_service
from motor.motor_asyncio import AsyncIOMotorDatabase
import re
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/trains", tags=["trains"])

@router.get("/", response_model=List[TrainBrief])
async def get_trains(
    limit: int = Query(100, le=500),
    skip: int = 0
):
    # Try fetching live trains from RailRadar API first
    live_trains = await railradar_service.get_all_live_trains()
    if live_trains:
        # Limit the results if necessary
        return live_trains[skip:skip+limit]

    # Fallback to MongoDB if API is down or unavailable
    trains_cursor = db.trains.find({}, {"_id": 1, "train_number": 1, "train_name": 1, "current_lat": 1, "current_lng": 1, "type": 1}).skip(skip).limit(limit)
    trains = await trains_cursor.to_list(length=limit)
    return trains

@router.get("/map", response_model=List[TrainBrief])
async def get_trains_map():
    # Try fetching live trains from RailRadar API for the map
    live_trains = await railradar_service.get_all_live_trains()
    if live_trains:
        # Assuming the API returns TrainBrief compatible data
        return live_trains

    # Fallback to MongoDB
    # Return more trains for the map, but only minimal data
    trains_cursor = db.trains.find({}, {"_id": 1, "train_number": 1, "train_name": 1, "current_lat": 1, "current_lng": 1, "type": 1})
    trains = await trains_cursor.to_list(length=2000)
    return trains

@router.get("/search", response_model=List[TrainBrief])
async def search_trains(q: str = Query(..., min_length=1)):
    # Simple regex search on train number or name in MongoDB
    # Live search from API might be better if supported
    query = {
        "$or": [
            {"train_number": {"$regex": q, "$options": "i"}},
            {"train_name": {"$regex": q, "$options": "i"}}
        ]
    }
    trains_cursor = db.trains.find(query, {"_id": 1, "train_number": 1, "train_name": 1, "current_lat": 1, "current_lng": 1, "type": 1}).limit(20)
    trains = await trains_cursor.to_list(length=20)
    return trains

@router.get("/{train_id}", response_model=Train)
async def get_train_by_id(train_id: str):
    # Try fetching live details from RailRadar API first (using train_number)
    # train_id can be train_number or MongoDB _id
    train_number = train_id
    if "_" in train_id: # likely a MongoDB _id
        train_number = train_id.split("_")[0]

    live_details = await railradar_service.get_live_train_details(train_number)
    if live_details:
        # If API returns detailed data, map it to our schema
        # Assuming the response format matches our Pydantic Train schema
        # We might need to add an id/_id field if it's missing
        if "_id" not in live_details and "id" not in live_details:
            live_details["_id"] = f"{live_details['train_number']}_{live_details.get('current_day', 1)}"
        return live_details

    # Fallback to MongoDB
    train = await db.trains.find_one({"_id": train_id})
    if not train:
        # Also try searching by train_number if _id is not found
        train = await db.trains.find_one({"train_number": train_id})
        if not train:
            raise HTTPException(status_code=404, detail="Train not found")
    return train
