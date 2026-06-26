import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function DashboardStatsCard({ icon, isLoading = false, label, value }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        height: '100%',
        p: 2.5,
        transition: 'box-shadow 180ms ease, transform 180ms ease',
        '&:hover': {
          boxShadow: '0 16px 36px rgba(37, 99, 235, 0.1)',
          transform: 'translateY(-2px)',
        },
      }}
    >
      <Stack direction="row" gap={1.5}>
        <Box
          sx={{
            alignItems: 'center',
            bgcolor: 'rgba(37, 99, 235, 0.08)',
            borderRadius: 2,
            color: 'primary.main',
            display: 'flex',
            flexShrink: 0,
            height: 44,
            justifyContent: 'center',
            width: 44,
          }}
        >
          {icon}
        </Box>
        <Box sx={{ minWidth: 0 }}>
          <Typography color="text.secondary" variant="body2">
            {label}
          </Typography>
          {isLoading ? (
            <Skeleton height={32} width={80} />
          ) : (
            <Typography fontWeight={900} variant="h5">
              {value}
            </Typography>
          )}
        </Box>
      </Stack>
    </Paper>
  );
}

export default DashboardStatsCard;
