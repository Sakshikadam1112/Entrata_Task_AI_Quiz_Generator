import axiosClient from '@/services/api/axiosClient';

export async function generateQuizApi(payload) {
  const response = await axiosClient.post('/quiz/generate', payload);
  return response.data;
}

export async function submitQuizApi(payload) {
  const response = await axiosClient.post('/quiz/submit', payload);
  return response.data;
}
