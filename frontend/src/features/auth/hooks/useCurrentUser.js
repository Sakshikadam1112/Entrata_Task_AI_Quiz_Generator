import { useQuery } from '@tanstack/react-query';

import { authService } from '@/features/auth/services/authService';
import { useAuthStore } from '@/store/authStore';

export function useCurrentUser() {
  const hasToken = useAuthStore((state) => Boolean(state.token));
  const setLoading = useAuthStore((state) => state.setLoading);
  const setUser = useAuthStore((state) => state.setUser);

  return useQuery({
    enabled: hasToken,
    queryFn: async () => {
      setLoading(true);
      return authService.getCurrentUser();
    },
    queryKey: ['auth', 'me'],
    retry: false,
    onSuccess: (user) => {
      setUser(user);
      setLoading(false);
    },
    onError: () => {
      setLoading(false);
    },
  });
}
