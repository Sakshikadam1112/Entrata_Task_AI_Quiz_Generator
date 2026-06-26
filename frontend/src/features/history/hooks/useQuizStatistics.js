import { useQuery } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { historyService } from '@/features/history/services/historyService';

function getStatisticsErrorMessage(error) {
  if (error?.response?.status === 401) {
    return 'Session expired.';
  }

  return error?.response?.data?.message || 'Unable to load statistics.';
}

export function useQuizStatistics() {
  return useQuery({
    queryFn: async () => {
      try {
        const response = await historyService.getQuizStatistics();
        return response?.data || response;
      } catch (error) {
        toast.error(getStatisticsErrorMessage(error));
        throw error;
      }
    },
    queryKey: ['quiz-statistics'],
    staleTime: 1000 * 60 * 5,
  });
}
