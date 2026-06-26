import Box from '@mui/material/Box';
import List from '@mui/material/List';
import ListItemButton from '@mui/material/ListItemButton';
import ListItemText from '@mui/material/ListItemText';
import { NavLink } from 'react-router-dom';

import { ROUTES } from '@/constants/routes';

const links = [
  { label: 'Dashboard', to: ROUTES.DASHBOARD },
  { label: 'Generate Quiz', to: ROUTES.QUIZ_GENERATE },
  { label: 'History', to: ROUTES.HISTORY },
];

function Sidebar() {
  return (
    <Box
      component="aside"
      sx={{
        display: { xs: 'none', md: 'block' },
        flexShrink: 0,
        bgcolor: '#111827',
        borderRight: '1px solid rgba(255, 255, 255, 0.08)',
        color: 'rgba(255, 255, 255, 0.82)',
        minHeight: 'calc(100vh - 72px)',
        p: 2,
        width: 240,
      }}
    >
      <List>
        {links.map((link) => (
          <ListItemButton
            component={NavLink}
            key={link.to}
            to={link.to}
            sx={{
              borderRadius: 2,
              mb: 0.5,
              '&.active': {
                bgcolor: 'rgba(37, 99, 235, 0.22)',
                color: 'common.white',
              },
              '&:hover': {
                bgcolor: 'rgba(255, 255, 255, 0.08)',
                color: 'common.white',
              },
            }}
          >
            <ListItemText
              primary={link.label}
              primaryTypographyProps={{ fontWeight: 700 }}
            />
          </ListItemButton>
        ))}
      </List>
    </Box>
  );
}

export default Sidebar;
