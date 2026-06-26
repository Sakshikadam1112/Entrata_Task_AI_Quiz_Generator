import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import Box from '@mui/material/Box';
import LinearProgress from '@mui/material/LinearProgress';
import Paper from '@mui/material/Paper';
import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function QuizGenerationLoader() {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(37, 99, 235, 0.14)',
        borderRadius: 2,
        p: 3,
      }}
    >
      <Stack gap={2.5}>
        <Stack alignItems="center" direction="row" gap={1.5}>
          <Box
            sx={{
              alignItems: 'center',
              animation: 'quizPulse 1.3s ease-in-out infinite',
              bgcolor: 'primary.main',
              borderRadius: 2,
              color: 'primary.contrastText',
              display: 'flex',
              height: 44,
              justifyContent: 'center',
              width: 44,
              '@keyframes quizPulse': {
                '0%, 100%': { transform: 'scale(1)' },
                '50%': { transform: 'scale(1.08)' },
              },
            }}
          >
            <AutoAwesomeRoundedIcon />
          </Box>
          <Box>
            <Typography fontWeight={700}>Generating quiz</Typography>
            <Typography color="text.secondary" variant="body2">
              Drafting questions, answers, and choices.
            </Typography>
          </Box>
        </Stack>
        <LinearProgress />
        <Stack gap={1}>
          <Skeleton height={24} variant="rounded" />
          <Skeleton height={24} variant="rounded" width="88%" />
          <Skeleton height={24} variant="rounded" width="72%" />
        </Stack>
      </Stack>
    </Paper>
  );
}

export default QuizGenerationLoader;
