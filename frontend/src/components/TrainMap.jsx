import React, { useEffect, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

// Custom train icon using the SVG path from the extracted project
const createTrainIcon = (type, isSelected, bearing = 0) => {
  const colorMap = {
    'Mail/Express': '#ef4444',
    'Superfast': '#3b82f6',
    'Passenger': '#22c55e',
    'Special': '#f59e0b',
    'default': '#6b7280'
  };

  const color = colorMap[type] || colorMap['default'];
  const size = isSelected ? 20 : 12;

  return L.divIcon({
    className: 'custom-train-marker',
    html: `
      <div style="width: ${size}px; height: ${size}px; display: flex; align-items: center; justify-content: center; transform: rotate(${bearing}deg);">
        <svg
          width="${size}"
          height="${size}"
          viewBox="0 0 24 24"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
          style="filter: drop-shadow(0px 1px 2px rgba(0,0,0,0.3));"
        >
          <path
            d="M12 2L19 21L12 17L5 21L12 2Z"
            fill="${isSelected ? '#facc15' : color}"
            stroke="white"
            stroke-width="1"
            stroke-linejoin="round"
          />
        </svg>
      </div>
    `,
    iconSize: [size, size],
    iconAnchor: [size / 2, size / 2],
  });
};

const TrainMap = ({ trains, onTrainClick, selectedTrainId }) => {
  return (
    <MapContainer 
      center={[20.5937, 78.9629]} // Center of India
      zoom={5} 
      style={{ height: '100%', width: '100%' }}
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      {trains.map((train) => (
        <Marker
          key={`${train.train_number}-${train.current_lat}-${train.current_lng}`}
          position={[train.current_lat, train.current_lng]}
          icon={createTrainIcon(train.type, train.train_number === selectedTrainId, train.bearing || 0)}
          eventHandlers={{
            click: () => onTrainClick(train.train_number),
          }}
        >
          <Popup>
            <div className="text-sm font-bold">
              {train.train_number} - {train.train_name}
            </div>
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  );
};

export default TrainMap;
