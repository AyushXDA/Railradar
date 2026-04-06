import React from 'react';
import { X, Train, Navigation, MapPin, Gauge, Clock } from 'lucide-react';

const TrainDetails = ({ train, onClose }) => {
  if (!train) return null;

  return (
    <div className="train-details-panel">
      <div className="panel-header">
        <div className="flex items-center gap-2">
          <Train size={20} className="text-blue-600" />
          <h2 className="text-lg font-bold truncate">{train.train_number} - {train.train_name}</h2>
        </div>
        <button onClick={onClose} className="close-btn">
          <X size={20} />
        </button>
      </div>

      <div className="panel-content">
        <div className="info-item">
          <div className="label"><MapPin size={16} /> Current Station</div>
          <div className="value">{train.current_station_name} ({train.current_station})</div>
        </div>

        {train.next_station_name && (
          <div className="info-item">
            <div className="label"><Navigation size={16} /> Next Station</div>
            <div className="value">{train.next_station_name} ({train.next_station})</div>
          </div>
        )}

        <div className="info-item">
          <div className="label"><Gauge size={16} /> Type</div>
          <div className="value">{train.type || 'N/A'}</div>
        </div>

        <div className="info-item">
          <div className="label"><Clock size={16} /> Current Day</div>
          <div className="value">Day {train.current_day}</div>
        </div>

        <div className="mt-4 p-4 bg-gray-50 rounded-lg">
          <h3 className="text-sm font-semibold text-gray-500 mb-2 uppercase tracking-wider">Coordinates</h3>
          <div className="flex justify-between">
            <span className="text-sm text-gray-700">Lat: {train.current_lat.toFixed(4)}</span>
            <span className="text-sm text-gray-700">Lng: {train.current_lng.toFixed(4)}</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TrainDetails;
