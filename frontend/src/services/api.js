import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api",
});

export async function listResource(resource, params = {}) {
  const { data } = await api.get(`/${resource}/`, { params });
  return Array.isArray(data) ? data : data.results;
}

export async function createResource(resource, payload) {
  const { data } = await api.post(`/${resource}/`, payload);
  return data;
}

export async function getDashboard() {
  const { data } = await api.get("/dashboard/");
  return data;
}

export default api;
