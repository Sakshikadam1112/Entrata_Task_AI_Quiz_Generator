import { useQuery } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { resultService } from '@/features/results/services/resultService';

function getResultErrorMessage(error) {
  if (!error?.response) {
    return 'Unable to load result.';
  }

  if (error.response.status === 401) {
    return 'Session expired.';
  }

  if (error.response.status === 404) {
    return 'Attempt not found.';
  }

  return error.response?.data?.message || 'Unable to load result.';
}

export function useQuizResult(attemptId) {
  return useQuery({
    enabled: Boolean(attemptId),
    queryFn: async () => {
      try {
        const response = await resultService.getQuizResult(attemptId);
        return response?.data || response;
      } catch (error) {
        toast.error(getResultErrorMessage(error));
        throw error;
      }
    },
    queryKey: ['quiz-result', attemptId],
    refetchOnMount: true,
    staleTime: 1000 * 60 * 5,
  });
}
