import Box from '@mui/material/Box';
import { Outlet } from 'react-router-dom';

import Navbar from '@/components/layout/Navbar';
import PageLayout from '@/components/layout/PageLayout';
import Sidebar from '@/components/layout/Sidebar';

function ProtectedLayout() {
  return (
    <Box sx={{ bgcolor: 'background.default', minHeight: '100vh' }}>
      <Navbar />
      <Box sx={{ display: 'flex' }}>
        <Sidebar />
        <PageLayout>
          <Outlet />
        </PageLayout>
      </Box>
    </Box>
  );
}

export default ProtectedLayout;
