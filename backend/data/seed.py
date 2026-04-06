import json
import os
from pymongo import MongoClient

def seed_db():
    mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    database_name = "railway_db"
    
    client = MongoClient(mongodb_url)
    db = client[database_name]
    
    # Drop existing collection for a fresh seed
    db.trains.drop()
    
    data_path = os.path.join(os.path.dirname(__file__), 'trains_data.json')
    
    if not os.path.exists(data_path):
        print(f"Error: Data file {data_path} not found.")
        return
        
    with open(data_path, 'r', encoding='utf-8') as f:
        trains = json.load(f)
        
    # Add an _id to each train for MongoDB
    for train in trains:
        train['_id'] = f"{train['train_number']}_{train['current_day']}_{train['departure_minutes']}"
        
    # Use insert_many for efficiency
    if trains:
        result = db.trains.insert_many(trains)
        print(f"Successfully seeded {len(result.inserted_ids)} trains to MongoDB.")
    else:
        print("No train data found to seed.")

if __name__ == "__main__":
    seed_db()
