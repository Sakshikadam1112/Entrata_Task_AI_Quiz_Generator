import Box from '@mui/material/Box';
import CircularProgress from '@mui/material/CircularProgress';
import LinearProgress from '@mui/material/LinearProgress';
import Paper from '@mui/material/Paper';
import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import { formatAttemptDate } from '@/features/history/utils/formatHistory';

function RecentAttemptsCard({ attempts = [], isLoading = false, statistics }) {
  const accuracy = Number(statistics?.accuracy_percentage) || 0;

  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: 2.5,
      }}
    >
      <Stack gap={2.5}>
        <Stack gap={0.5}>
          <Typography fontWeight={900} variant="h6">
            Recent Performance
          </Typography>
          <Typography color="text.secondary" variant="body2">
            Last 5 attempts and overall accuracy.
          </Typography>
        </Stack>

        <Stack alignItems="center" direction="row" gap={2}>
          <Box sx={{ display: 'grid', placeItems: 'center', position: 'relative' }}>
            <CircularProgress size={72} thickness={5} value={accuracy} variant="determinate" />
            <Typography fontWeight={900} sx={{ position: 'absolute' }} variant="body2">
              {accuracy}%
            </Typography>
          </Box>
          <Box sx={{ flex: 1 }}>
            <Typography color="text.secondary" variant="body2">
              Accuracy Progress
            </Typography>
            <LinearProgress
              value={accuracy}
              variant="determinate"
              sx={{ borderRadius: 999, height: 8, mt: 1 }}
            />
          </Box>
        </Stack>

        <Stack gap={1.25}>
          {isLoading
            ? Array.from({ length: 5 }, (_, index) => (
                <Skeleton height={42} key={index} variant="rounded" />
              ))
            : attempts.slice(0, 5).map((attempt) => (
                <Box
                  key={attempt.attempt_id}
                  sx={{
                    alignItems: 'center',
                    display: 'flex',
                    gap: 1.5,
                    justifyContent: 'space-between',
                  }}
                >
                  <Box sx={{ minWidth: 0 }}>
                    <Typography fontWeight={800} noWrap>
                      {attempt.topic || 'Untitled Quiz'}
                    </Typography>
                    <Typography color="text.secondary" variant="caption">
                      {formatAttemptDate(attempt.submitted_at)}
                    </Typography>
                  </Box>
                  <Typography color="primary.main" fontWeight={900}>
                    {attempt.percentage ?? 0}%
                  </Typography>
                </Box>
              ))}
        </Stack>
      </Stack>
    </Paper>
  );
}

export default RecentAttemptsCard;
