import Box from '@mui/material/Box';
import LinearProgress from '@mui/material/LinearProgress';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function ProgressTracker({ currentQuestionNumber, progress, totalQuestions }) {
  return (
    <Stack gap={1.5}>
      <Box
        sx={{
          alignItems: 'center',
          display: 'flex',
          gap: 2,
          justifyContent: 'space-between',
        }}
      >
        <Typography fontWeight={700}>
          Question {currentQuestionNumber} of {totalQuestions}
        </Typography>
        <Typography color="text.secondary" fontWeight={700} variant="body2">
          {Math.round(progress)}%
        </Typography>
      </Box>
      <LinearProgress
        aria-label="Quiz progress"
        value={progress}
        variant="determinate"
        sx={{
          borderRadius: 999,
          height: 10,
          '& .MuiLinearProgress-bar': {
            borderRadius: 999,
            transition: 'transform 300ms ease',
          },
        }}
      />
    </Stack>
  );
}

export default ProgressTracker;
