import { getCurrentUserApi, loginApi, registerApi } from '@/features/auth/api/authApi';

export const authService = {
  login: loginApi,
  register: registerApi,
  getCurrentUser: getCurrentUserApi,
};
