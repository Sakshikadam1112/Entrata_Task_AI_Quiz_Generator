import { useMutation } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { useNavigate } from 'react-router-dom';

import { authService } from '@/features/auth/services/authService';
import { useAuthStore } from '@/store/authStore';

export function useRegister() {
  const login = useAuthStore((state) => state.login);
  const navigate = useNavigate();

  return useMutation({
    mutationFn: ({ confirmPassword: _confirmPassword, ...payload }) =>
      authService.register(payload),
    onSuccess: (data) => {
      login({ token: data.access_token, user: data.user });
      toast.success('Account created');
      navigate('/dashboard', { replace: true });
    },
  });
}
