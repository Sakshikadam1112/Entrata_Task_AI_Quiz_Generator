import CssBaseline from '@mui/material/CssBaseline';
import { QueryClientProvider } from '@tanstack/react-query';
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { Toaster } from 'react-hot-toast';
import { BrowserRouter } from 'react-router-dom';

import App from '@/App';
import { queryClient } from '@/app/queryClient';
import { AppThemeProvider } from '@/theme';
import '@/styles/global.css';

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <AppThemeProvider>
        <CssBaseline />
        <BrowserRouter>
          <App />
        </BrowserRouter>
        <Toaster position="top-right" toastOptions={{ duration: 3500 }} />
      </AppThemeProvider>
    </QueryClientProvider>
  </StrictMode>,
);
