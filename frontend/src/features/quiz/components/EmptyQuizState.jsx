import QuizRoundedIcon from '@mui/icons-material/QuizRounded';
import Button from '@mui/material/Button';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function EmptyQuizState({ onGenerate }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: { xs: 3, md: 5 },
      }}
    >
      <Stack alignItems="center" gap={2} textAlign="center">
        <QuizRoundedIcon color="primary" sx={{ fontSize: 48 }} />
        <Stack gap={0.75}>
          <Typography component="h1" fontWeight={800} variant="h4">
            No quiz found.
          </Typography>
          <Typography color="text.secondary">Please generate a quiz first.</Typography>
        </Stack>
        <Button onClick={onGenerate} variant="contained">
          Generate Quiz
        </Button>
      </Stack>
    </Paper>
  );
}

export default EmptyQuizState;
