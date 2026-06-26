import { useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { useNavigate } from 'react-router-dom';

import { quizService } from '@/features/quiz/services/quizService';
import { useQuizStore } from '@/store/quizStore';

function getSubmitErrorMessage(error) {
  if (!error?.response) {
    return 'Network error.';
  }

  if (error.response.status === 401) {
    return 'Session expired.';
  }

  if (error.response.status === 404) {
    return 'Quiz not found.';
  }

  return error.response?.data?.message || 'Failed to submit quiz.';
}

function getAttempt(response) {
  return response?.data || response?.attempt || response;
}

function getAttemptId(attempt) {
  return attempt?.attempt_id || attempt?.attemptId || attempt?.id;
}

export function useSubmitQuiz() {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const setCurrentAttempt = useQuizStore((state) => state.setCurrentAttempt);

  return useMutation({
    mutationFn: quizService.submitQuiz,
    onError: (error) => {
      toast.error(getSubmitErrorMessage(error));
    },
    onSuccess: (response) => {
      const attempt = getAttempt(response);
      const attemptId = getAttemptId(attempt);

      if (!attemptId) {
        toast.error('Failed to submit quiz.');
        return;
      }

      setCurrentAttempt(attempt);
      queryClient.invalidateQueries({ queryKey: ['quiz-history'] });
      queryClient.invalidateQueries({ queryKey: ['quiz-statistics'] });
      toast.success(response?.message || 'Quiz submitted successfully');
      navigate(`/result/${attemptId}`);
    },
  });
}
