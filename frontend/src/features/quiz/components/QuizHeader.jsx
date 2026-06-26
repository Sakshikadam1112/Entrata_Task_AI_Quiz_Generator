import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function QuizHeader({ answeredCount, topic, totalQuestions }) {
  return (
    <Paper
      sx={{
        background:
          'linear-gradient(135deg, rgba(37, 99, 235, 0.98) 0%, rgba(15, 118, 110, 0.94) 100%)',
        borderRadius: 2,
        color: 'primary.contrastText',
        overflow: 'hidden',
        p: { xs: 3, md: 4 },
        position: 'relative',
      }}
    >
      <Box
        sx={{
          border: '1px solid rgba(255, 255, 255, 0.22)',
          borderRadius: '999px',
          height: 180,
          position: 'absolute',
          right: -64,
          top: -72,
          width: 180,
        }}
      />
      <Stack gap={1} position="relative">
        <Typography component="h1" fontWeight={800} variant="h3">
          {topic}
        </Typography>
        <Typography sx={{ color: 'rgba(255, 255, 255, 0.84)' }}>
          {answeredCount} / {totalQuestions} Questions Answered
        </Typography>
      </Stack>
    </Paper>
  );
}

export default QuizHeader;
