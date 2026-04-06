# Railway Live Tracking Dashboard

A full-stack railway live tracking dashboard built with **React.js**, **FastAPI**, and **MongoDB**. This project visualizes real-time (mocked) train positions across India on an interactive map.

## 🚀 Features
- **Interactive Map**: Real-time visualization of train markers using Leaflet.
- **Train Details**: Click any marker to view detailed information (train number, name, current/next station, etc.).
- **Live Search**: Search for trains by name or number.
- **Real-Time API Integration**: Integrates with the RailRadar API for live train positions and details.
- **RESTful API**: Clean FastAPI backend serving train data from MongoDB with API fallback.
- **Responsive UI**: Modern, clean dashboard layout.

## 🛠️ Tech Stack
- **Frontend**: React.js, Leaflet, Axios, Lucide React, Vite.
- **Backend**: Python, FastAPI, Motor (Async MongoDB driver), Pydantic.
- **Database**: MongoDB.

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js & npm
- MongoDB (running locally or on Atlas)

### 1. Data Extraction & Seeding
First, extract the raw data and seed your MongoDB database:
```bash
# Extract data from source
python extract_data.py

# Seed MongoDB
python backend/data/seed.py
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
The dashboard will be available at `http://localhost:5173`.

---

## 🎤 Interview Explanation Guide

When explaining this project in an interview, focus on these key architectural decisions:

### 1. Data Modeling
- "I chose **MongoDB** because train data (positions, schedules, status) is often semi-structured. MongoDB's document model allows for flexible schemas, making it easy to store varying levels of detail for different train types."

### 2. Backend Architecture
- "The backend is built with **FastAPI**, which provides high performance and automatic OpenAPI (Swagger) documentation. I used **Motor** for asynchronous database operations to ensure the API remains responsive even under load."
- "I implemented a modular structure with separate **Routers** for endpoints, **Schemas** for data validation (Pydantic), and **Database** configuration."

### 3. Frontend Visualization
- "For the map, I used **React-Leaflet**. Each train marker is a custom SVG component that renders based on the train's category (Express, Superfast, etc.)."
- "I implemented a side-panel for details to keep the map area clean and focused on visualization."

### 4. Data Extraction Logic
- "The project involved transforming a large dataset of extracted train positions into a normalized format. I wrote a Python script to clean the raw data, handle missing coordinates, and seed the MongoDB collection."

### 5. Challenges Faced
- "One interesting challenge was handling the visualization of thousands of markers. I optimized this by serving a lightweight 'brief' version of the train data for the map markers and only fetching full details when a specific train is clicked."
