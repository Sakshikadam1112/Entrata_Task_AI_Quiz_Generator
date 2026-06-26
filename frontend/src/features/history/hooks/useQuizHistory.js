import { useQuery } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { historyService } from '@/features/history/services/historyService';
import { buildHistoryParams } from '@/features/history/utils/historyQuery';

function getHistoryErrorMessage(error) {
  if (!error?.response) {
    return 'Unable to load quiz history.';
  }

  if (error.response.status === 401) {
    return 'Session expired.';
  }

  return error.response?.data?.message || 'Unable to load quiz history.';
}

export function useQuizHistory(query) {
  return useQuery({
    queryFn: async () => {
      try {
        const response = await historyService.getQuizHistory(buildHistoryParams(query));
        return response?.data || response;
      } catch (error) {
        toast.error(getHistoryErrorMessage(error));
        throw error;
      }
    },
    queryKey: ['quiz-history', query],
    keepPreviousData: true,
    staleTime: 1000 * 60 * 2,
  });
}
