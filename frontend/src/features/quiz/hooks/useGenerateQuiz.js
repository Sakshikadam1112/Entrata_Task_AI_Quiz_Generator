import { useMutation } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { useNavigate } from 'react-router-dom';

import { quizService } from '@/features/quiz/services/quizService';
import { useQuizStore } from '@/store/quizStore';

function getErrorMessage(error) {
  if (!error?.response) {
    return 'Network error.';
  }

  return error.response?.data?.message || 'Unable to generate quiz.';
}

export function useGenerateQuiz() {
  const navigate = useNavigate();
  const setCurrentQuiz = useQuizStore((state) => state.setCurrentQuiz);

  return useMutation({
    mutationFn: quizService.generateQuiz,
    onError: (error) => {
      toast.error(getErrorMessage(error));
    },
    onSuccess: (response) => {
      const quiz = response?.data;
      const quizId = quiz?.quiz_id;

      if (!quizId) {
        toast.error('Unable to generate quiz.');
        return;
      }

      setCurrentQuiz(quiz);
      toast.success(response?.message || 'Quiz generated successfully');
      navigate(`/quiz/${quizId}`);
    },
  });
}
