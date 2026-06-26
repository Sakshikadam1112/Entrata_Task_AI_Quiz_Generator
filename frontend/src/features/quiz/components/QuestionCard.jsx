import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function QuestionCard({ question, questionNumber }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: { xs: 2.5, md: 3 },
      }}
    >
      <Stack gap={1.5}>
        <Typography color="primary.main" fontWeight={800} variant="subtitle2">
          Question {questionNumber}
        </Typography>
        <Typography component="h2" fontWeight={800} variant="h5">
          {question}
        </Typography>
      </Stack>
    </Paper>
  );
}

export default QuestionCard;
