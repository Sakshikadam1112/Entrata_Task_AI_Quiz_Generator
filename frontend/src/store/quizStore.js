import { create } from 'zustand';

export const useQuizStore = create((set) => ({
  currentQuiz: null,
  currentAttempt: null,
  setCurrentQuiz: (currentQuiz) => set({ currentQuiz }),
  clearCurrentQuiz: () => set({ currentQuiz: null }),
  setCurrentAttempt: (currentAttempt) => set({ currentAttempt }),
  resetQuizState: () => set({ currentQuiz: null, currentAttempt: null }),
}));
