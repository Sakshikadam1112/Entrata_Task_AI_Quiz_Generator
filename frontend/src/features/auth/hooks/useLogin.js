import { useMutation } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import { useNavigate } from 'react-router-dom';

import { authService } from '@/features/auth/services/authService';
import { useAuthStore } from '@/store/authStore';

export function useLogin() {
  const login = useAuthStore((state) => state.login);
  const navigate = useNavigate();

  return useMutation({
    mutationFn: authService.login,
    onSuccess: (data) => {
      login({ token: data.access_token, user: data.user });
      toast.success('Welcome back');
      navigate('/dashboard', { replace: true });
    },
  });
}
