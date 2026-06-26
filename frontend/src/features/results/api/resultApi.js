import axiosClient from '@/services/api/axiosClient';

export async function getQuizResultApi(attemptId) {
  const response = await axiosClient.get(`/quiz/attempt/${attemptId}`);
  return response.data;
}
