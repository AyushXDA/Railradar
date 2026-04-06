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

