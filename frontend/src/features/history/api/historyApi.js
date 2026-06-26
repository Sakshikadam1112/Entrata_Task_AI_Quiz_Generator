import axiosClient from '@/services/api/axiosClient';

export async function getQuizHistoryApi(params) {
  const response = await axiosClient.get('/history', { params });
  return response.data;
}

export async function getQuizStatisticsApi() {
  const response = await axiosClient.get('/history/stats');
  return response.data;
}

export async function deleteAttemptApi(attemptId) {
  const response = await axiosClient.delete(`/history/attempt/${attemptId}`);
  return response.data;
}
