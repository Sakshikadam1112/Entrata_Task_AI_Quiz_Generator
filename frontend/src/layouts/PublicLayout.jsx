import Box from '@mui/material/Box';
import Container from '@mui/material/Container';
import { Outlet } from 'react-router-dom';

function PublicLayout() {
  return (
    <Box component="main" sx={{ minHeight: '100vh', py: 4 }}>
      <Container maxWidth="sm">
        <Outlet />
      </Container>
    </Box>
  );
}

export default PublicLayout;
