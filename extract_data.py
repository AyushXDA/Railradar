
import json
import os

def extract_train_data(file_path, output_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # The file is actually a JSON string
            data = json.loads(content)
            
            if data.get('success') and 'data' in data:
                trains = data['data']
                
                # Normalize data for MongoDB
                normalized_trains = []
                for train in trains:
                    normalized_train = {
                        "train_number": train.get("train_number"),
                        "train_name": train.get("train_name"),
                        "type": train.get("type"),
                        "current_station": train.get("current_station"),
                        "current_station_name": train.get("current_station_name"),
                        "current_lat": float(train.get("current_lat") or 0),
                        "current_lng": float(train.get("current_lng") or 0),
                        "next_station": train.get("next_station"),
                        "next_station_name": train.get("next_station_name"),
                        "next_lat": float(train.get("next_lat") or 0) if train.get("next_lat") else None,
                        "next_lng": float(train.get("next_lng") or 0) if train.get("next_lng") else None,
                        "current_day": int(train.get("current_day") or 1),
                        "departure_minutes": int(train.get("departure_minutes") or 0),
                        "next_arrival_minutes": int(train.get("next_arrival_minutes") or 0) if train.get("next_arrival_minutes") else None,
                        "curr_distance": float(train.get("curr_distance") or 0),
                        "next_distance": float(train.get("next_distance") or 0) if train.get("next_distance") else None
                    }
                    normalized_trains.append(normalized_train)
                
                # Create directory if it doesn't exist
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                
                with open(output_path, 'w', encoding='utf-8') as out_f:
                    json.dump(normalized_trains, out_f, indent=2)
                
                print(f"Successfully extracted {len(normalized_trains)} trains to {output_path}")
            else:
                print("Invalid data format in the source file.")
    except Exception as e:
        print(f"Error during extraction: {e}")

if __name__ == "__main__":
    source_file = r"d:\Downloads\railradar.in\api.railradar.in\api\v1\trains\live-map.html"
    target_file = r"d:\Downloads\railradar.in\backend\data\trains_data.json"
    extract_train_data(source_file, target_file)
