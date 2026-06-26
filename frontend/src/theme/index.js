import { createTheme, ThemeProvider } from '@mui/material/styles';
import { createElement } from 'react';

import { palette } from '@/theme/palette';
import { typography } from '@/theme/typography';

export const theme = createTheme({
  palette,
  typography,
  shape: {
    borderRadius: 8,
  },
  breakpoints: {
    values: {
      xs: 0,
      sm: 600,
      md: 900,
      lg: 1200,
      xl: 1536,
    },
  },
  components: {
    MuiButton: {
      defaultProps: {
        disableElevation: true,
      },
      styleOverrides: {
        root: {
          borderRadius: 8,
        },
      },
    },
  },
});

export function AppThemeProvider({ children }) {
  return createElement(ThemeProvider, { theme }, children);
}
