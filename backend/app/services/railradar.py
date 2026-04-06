import httpx
import logging
from app.database import settings

logger = logging.getLogger(__name__)

class RailRadarService:
    def __init__(self):
        self.api_key = settings.railradar_api_key
        self.base_url = settings.railradar_api_url
        self.headers = {
            "X-API-Key": self.api_key,
            "Accept": "application/json"
        }

    async def get_live_train_details(self, train_number: str):
        """
        Fetches live train details from the RailRadar API.
        """
        url = f"{self.base_url}/trains/{train_number}"
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers, timeout=10.0)
                if response.status_code == 200:
                    data = response.json()
                    if data.get("success"):
                        # Extract the train data (usually in data['data'])
                        return data.get("data")
                elif response.status_code == 404:
                    logger.warning(f"Train {train_number} not found in RailRadar API")
                else:
                    logger.error(f"RailRadar API error: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Error calling RailRadar API: {str(e)}")
        
        return None

    async def get_all_live_trains(self):
        """
        Fetches all live trains for the map.
        Note: The example provided was for a single train. 
        Assuming there's an endpoint for all trains based on previous extracted structure.
        """
        url = f"{self.base_url}/trains"
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers, timeout=15.0)
                if response.status_code == 200:
                    data = response.json()
                    if data.get("success"):
                        return data.get("data")
        except Exception as e:
            logger.error(f"Error calling RailRadar API for all trains: {str(e)}")
        
        return None

railradar_service = RailRadarService()
