import { useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { historyService } from '@/features/history/services/historyService';

function getDeleteErrorMessage(error) {
  if (!error?.response) {
    return 'Failed to delete attempt.';
  }

  if (error.response.status === 401) {
    return 'Session expired.';
  }

  return error.response?.data?.message || 'Failed to delete attempt.';
}

export function useDeleteAttempt() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: historyService.deleteAttempt,
    onError: (error) => {
      toast.error(getDeleteErrorMessage(error));
    },
    onSuccess: () => {
      toast.success('Quiz attempt deleted');
      queryClient.invalidateQueries({ queryKey: ['quiz-history'] });
      queryClient.invalidateQueries({ queryKey: ['quiz-statistics'] });
    },
  });
}
