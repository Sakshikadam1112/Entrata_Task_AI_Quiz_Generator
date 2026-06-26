import { Navigate } from 'react-router-dom';

import ProtectedRoute from '@/components/layout/ProtectedRoute';
import ProtectedLayout from '@/layouts/ProtectedLayout';
import PublicLayout from '@/layouts/PublicLayout';
import DashboardPage from '@/pages/DashboardPage';
import HistoryDetailPage from '@/pages/HistoryDetailPage';
import HistoryPage from '@/pages/HistoryPage';
import LoginPage from '@/pages/LoginPage';
import NotFoundPage from '@/pages/NotFoundPage';
import QuizAttemptPage from '@/pages/QuizAttemptPage';
import QuizGeneratePage from '@/pages/QuizGeneratePage';
import RegisterPage from '@/pages/RegisterPage';
import ResultPage from '@/pages/ResultPage';

export const routes = [
  {
    element: <PublicLayout />,
    children: [
      { path: '/', element: <Navigate to="/login" replace /> },
      { path: '/login', element: <LoginPage /> },
      { path: '/register', element: <RegisterPage /> },
    ],
  },
  {
    element: (
      <ProtectedRoute>
        <ProtectedLayout />
      </ProtectedRoute>
    ),
    children: [
      { path: '/dashboard', element: <DashboardPage /> },
      { path: '/quiz/generate', element: <QuizGeneratePage /> },
      { path: '/quiz/:id', element: <QuizAttemptPage /> },
      { path: '/result/:attemptId', element: <ResultPage /> },
      { path: '/history', element: <HistoryPage /> },
      { path: '/history/:attemptId', element: <HistoryDetailPage /> },
    ],
  },
  { path: '*', element: <NotFoundPage /> },
];
