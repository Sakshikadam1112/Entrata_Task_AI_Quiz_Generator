import {
  deleteAttemptApi,
  getQuizHistoryApi,
  getQuizStatisticsApi,
} from '@/features/history/api/historyApi';

export const historyService = {
  deleteAttempt: deleteAttemptApi,
  getQuizHistory: getQuizHistoryApi,
  getQuizStatistics: getQuizStatisticsApi,
};
