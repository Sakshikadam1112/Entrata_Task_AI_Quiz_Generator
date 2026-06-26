import LogoutRoundedIcon from '@mui/icons-material/LogoutRounded';
import AppBar from '@mui/material/AppBar';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Toolbar from '@mui/material/Toolbar';
import Typography from '@mui/material/Typography';
import { useNavigate } from 'react-router-dom';

import { useAuthStore } from '@/store/authStore';
import { useQuizStore } from '@/store/quizStore';
import { APP_NAME } from '@/utils/constants';

function Navbar() {
  const navigate = useNavigate();
  const logout = useAuthStore((state) => state.logout);
  const resetQuizState = useQuizStore((state) => state.resetQuizState);

  const handleLogout = () => {
    logout();
    resetQuizState();
    navigate('/login', { replace: true });
  };

  return (
    <AppBar
      elevation={0}
      position="sticky"
      sx={{
        bgcolor: '#0f172a',
        borderBottom: '1px solid rgba(255, 255, 255, 0.08)',
        color: 'common.white',
        zIndex: (theme) => theme.zIndex.drawer + 1,
      }}
    >
      <Toolbar sx={{ minHeight: 72, px: { xs: 2, md: 3 } }}>
        <Typography fontWeight={700} variant="h6">
          {APP_NAME}
        </Typography>
        <Box sx={{ flex: 1 }} />
        <Button
          color="inherit"
          onClick={handleLogout}
          startIcon={<LogoutRoundedIcon />}
          sx={{
            borderColor: 'rgba(255, 255, 255, 0.24)',
            color: 'common.white',
            '&:hover': {
              bgcolor: 'rgba(255, 255, 255, 0.08)',
              borderColor: 'rgba(255, 255, 255, 0.4)',
            },
          }}
          variant="outlined"
        >
          Logout
        </Button>
      </Toolbar>
    </AppBar>
  );
}

export default Navbar;
