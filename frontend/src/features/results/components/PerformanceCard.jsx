import AssignmentTurnedInRoundedIcon from '@mui/icons-material/AssignmentTurnedInRounded';
import CloseRoundedIcon from '@mui/icons-material/CloseRounded';
import PercentRoundedIcon from '@mui/icons-material/PercentRounded';
import QuizRoundedIcon from '@mui/icons-material/QuizRounded';
import Box from '@mui/material/Box';
import Grid from '@mui/material/Grid';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function getPerformanceMessage(percentage = 0) {
  if (percentage >= 90) {
    return 'Excellent work!';
  }

  if (percentage >= 80) {
    return 'Great job!';
  }

  if (percentage >= 50) {
    return 'Good attempt!';
  }

  return 'Keep practicing!';
}

function StatItem({ icon, label, value }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        height: '100%',
        p: 2,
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
            height: 42,
            justifyContent: 'center',
            width: 42,
          }}
        >
          {icon}
        </Box>
        <Box>
          <Typography color="text.secondary" variant="body2">
            {label}
          </Typography>
          <Typography fontWeight={800} variant="h6">
            {value}
          </Typography>
        </Box>
      </Stack>
    </Paper>
  );
}

function PerformanceCard({ correctAnswers, percentage, score, totalQuestions, wrongAnswers }) {
  return (
    <Stack gap={2}>
      <Paper
        sx={{
          background:
            'linear-gradient(135deg, rgba(37, 99, 235, 0.98) 0%, rgba(15, 118, 110, 0.94) 100%)',
          borderRadius: 2,
          color: 'primary.contrastText',
          p: { xs: 3, md: 4 },
        }}
      >
        <Stack gap={1}>
          <Typography fontWeight={900} variant="h4">
            {getPerformanceMessage(percentage)}
          </Typography>
          <Typography sx={{ color: 'rgba(255, 255, 255, 0.84)' }}>
            You answered {correctAnswers} out of {totalQuestions} questions correctly.
          </Typography>
        </Stack>
      </Paper>

      <Grid container spacing={2}>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatItem icon={<AssignmentTurnedInRoundedIcon />} label="Score" value={score} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatItem icon={<QuizRoundedIcon />} label="Total Questions" value={totalQuestions} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatItem icon={<CloseRoundedIcon />} label="Wrong Answers" value={wrongAnswers} />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatItem icon={<PercentRoundedIcon />} label="Percentage" value={`${percentage}%`} />
        </Grid>
      </Grid>
    </Stack>
  );
}

export default PerformanceCard;
