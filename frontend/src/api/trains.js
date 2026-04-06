import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
});

export const getTrainsMap = async () => {
  const response = await api.get('/trains/map');
  return response.data;
};

export const getTrainDetails = async (trainId) => {
  const response = await api.get(`/trains/${trainId}`);
  return response.data;
};

export const searchTrains = async (query) => {
  const response = await api.get(`/trains/search?q=${query}`);
  return response.data;
};

export default api;
