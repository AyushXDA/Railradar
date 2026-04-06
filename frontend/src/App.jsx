import React, { useState, useEffect } from 'react';
import TrainMap from './components/TrainMap';
import TrainDetails from './components/TrainDetails';
import { getTrainsMap, getTrainDetails, searchTrains } from './api/trains';
import { Search, Map as MapIcon, Train, Filter, Menu } from 'lucide-react';
import './App.css';

function App() {
  const [trains, setTrains] = useState([]);
  const [selectedTrain, setSelectedTrain] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchTrains();
    
    // Real-time updates: refresh map every 30 seconds
    const interval = setInterval(() => {
      fetchTrains(false); // fetch without showing loading state
    }, 30000);

    return () => clearInterval(interval);
  }, []);

  const fetchTrains = async (showLoading = true) => {
    try {
      if (showLoading) setLoading(true);
      const data = await getTrainsMap();
      setTrains(data);
      setError(null);
    } catch (err) {
      console.error('Error fetching trains:', err);
      if (showLoading) setError('Failed to load train data. Make sure the backend is running.');
    } finally {
      if (showLoading) setLoading(false);
    }
  };

  const handleTrainClick = async (trainId) => {
    try {
      const details = await getTrainDetails(trainId);
      setSelectedTrain(details);
    } catch (err) {
      console.error('Error fetching train details:', err);
    }
  };

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!searchQuery.trim()) {
      fetchTrains();
      return;
    }
    try {
      setLoading(true);
      const results = await searchTrains(searchQuery);
      setTrains(results);
    } catch (err) {
      console.error('Search error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="header-logo">
          <Train size={24} className="text-blue-600" />
          <h1>RailRadar</h1>
        </div>
        <form onSubmit={handleSearch} className="header-search">
          <Search size={18} className="search-icon" />
          <input 
            type="text" 
            placeholder="Search train by name or number..." 
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </form>
        <div className="header-actions">
          <button onClick={fetchTrains} className="refresh-btn">Refresh</button>
        </div>
      </header>

      <main className="app-main">
        <div className="map-wrapper">
          {loading && <div className="loading-overlay">Loading Train Data...</div>}
          {error && <div className="error-overlay">{error}</div>}
          <TrainMap 
            trains={trains} 
            onTrainClick={handleTrainClick}
            selectedTrainId={selectedTrain?.train_number}
          />
        </div>

        {selectedTrain && (
          <TrainDetails 
            train={selectedTrain} 
            onClose={() => setSelectedTrain(null)} 
          />
        )}
      </main>

      <footer className="app-footer">
        <p>RailRadar Dashboard &copy; 2026 | Powered by FastAPI, MongoDB & React</p>
      </footer>
    </div>
  );
}

export default App;
