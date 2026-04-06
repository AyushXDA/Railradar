from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import trains
import uvicorn

app = FastAPI(title="Railway Live Tracking Dashboard API")

# Add CORS support
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For demo purposes, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(trains.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Railway Live Tracking API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
