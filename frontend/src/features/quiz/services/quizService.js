import { generateQuizApi, submitQuizApi } from '@/features/quiz/api/quizApi';

export const quizService = {
  generateQuiz: generateQuizApi,
  submitQuiz: submitQuizApi,
};
