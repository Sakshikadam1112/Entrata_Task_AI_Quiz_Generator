import axiosClient from '@/services/api/axiosClient';

export async function loginApi(payload) {
  const response = await axiosClient.post('/auth/login', payload);
  return response.data;
}

export async function registerApi(payload) {
  const response = await axiosClient.post('/auth/register', payload);
  return response.data;
}

export async function getCurrentUserApi() {
  const response = await axiosClient.get('/auth/me');
  return response.data;
}
