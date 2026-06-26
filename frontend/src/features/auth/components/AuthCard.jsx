import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import PropTypes from 'prop-types';

import { APP_NAME } from '@/utils/constants';

function AuthCard({ children, subtitle, title }) {
  return (
    <Box sx={{ width: '100%' }}>
      <Paper
        elevation={8}
        sx={{
          borderRadius: 3,
          overflow: 'hidden',
        }}
      >
        <Box
          sx={{
            bgcolor: 'primary.main',
            color: 'primary.contrastText',
            px: { xs: 3, sm: 4 },
            py: 3,
          }}
        >
          <Typography fontWeight={700} variant="overline">
            {APP_NAME}
          </Typography>
          <Typography sx={{ mt: 1 }} variant="h4">
            {title}
          </Typography>
          <Typography sx={{ mt: 1, opacity: 0.88 }} variant="body2">
            {subtitle}
          </Typography>
        </Box>
        <Stack gap={2.5} sx={{ px: { xs: 3, sm: 4 }, py: 4 }}>
          {children}
        </Stack>
      </Paper>
    </Box>
  );
}

AuthCard.propTypes = {
  children: PropTypes.node.isRequired,
  subtitle: PropTypes.string.isRequired,
  title: PropTypes.string.isRequired,
};

export default AuthCard;
