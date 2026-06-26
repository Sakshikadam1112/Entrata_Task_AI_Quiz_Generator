import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import CircularScore from '@/features/results/components/CircularScore';

function ScoreCard({ percentage, score, totalQuestions }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        alignItems: 'center',
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        display: 'flex',
        justifyContent: 'center',
        p: { xs: 3, md: 4 },
      }}
    >
      <Stack alignItems="center" gap={2} textAlign="center">
        <CircularScore percentage={percentage} score={score} totalQuestions={totalQuestions} />
        <Stack gap={0.5}>
          <Typography fontWeight={800} variant="h5">
            Quiz Complete
          </Typography>
          <Typography color="text.secondary">Your score is ready for review.</Typography>
        </Stack>
      </Stack>
    </Paper>
  );
}

export default ScoreCard;
