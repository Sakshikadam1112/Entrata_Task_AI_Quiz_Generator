import { create } from 'zustand';

import { STORAGE_KEYS } from '@/utils/constants';
import { getStorageItem, removeStorageItem, setStorageItem } from '@/utils/storage';

export const useAuthStore = create((set) => ({
  token: getStorageItem(STORAGE_KEYS.AUTH_TOKEN),
  user: null,
  isLoading: false,
  isAuthenticated: Boolean(getStorageItem(STORAGE_KEYS.AUTH_TOKEN)),
  login: ({ token, user }) => {
    setStorageItem(STORAGE_KEYS.AUTH_TOKEN, token);
    set({ token, user, isAuthenticated: Boolean(token), isLoading: false });
  },
  setToken: (token) => {
    setStorageItem(STORAGE_KEYS.AUTH_TOKEN, token);
    set({ token, isAuthenticated: Boolean(token) });
  },
  setUser: (user) => set({ user }),
  setLoading: (isLoading) => set({ isLoading }),
  clearAuth: () => {
    removeStorageItem(STORAGE_KEYS.AUTH_TOKEN);
    set({ token: null, user: null, isAuthenticated: false, isLoading: false });
  },
  logout: () => {
    removeStorageItem(STORAGE_KEYS.AUTH_TOKEN);
    set({ token: null, user: null, isAuthenticated: false, isLoading: false });
  },
}));
