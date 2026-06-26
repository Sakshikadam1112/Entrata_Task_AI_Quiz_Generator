import CancelRoundedIcon from '@mui/icons-material/CancelRounded';
import CheckCircleRoundedIcon from '@mui/icons-material/CheckCircleRounded';
import Box from '@mui/material/Box';
import Chip from '@mui/material/Chip';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function AnswerLine({ label, value }) {
  return (
    <Box>
      <Typography color="text.secondary" fontWeight={700} variant="body2">
        {label}
      </Typography>
      <Typography fontWeight={800}>{value || 'Not answered'}</Typography>
    </Box>
  );
}

function QuestionReviewCard({ feedback, questionNumber }) {
  const isCorrect = Boolean(feedback.is_correct);

  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: isCorrect ? 'rgba(22, 163, 74, 0.28)' : 'rgba(220, 38, 38, 0.24)',
        borderRadius: 2,
        p: { xs: 2.5, md: 3 },
      }}
    >
      <Stack gap={2}>
        <Stack
          alignItems={{ xs: 'flex-start', sm: 'center' }}
          direction={{ xs: 'column', sm: 'row' }}
          gap={1.5}
          justifyContent="space-between"
        >
          <Typography color="primary.main" fontWeight={900} variant="subtitle2">
            Question {questionNumber}
          </Typography>
          <Chip
            color={isCorrect ? 'success' : 'error'}
            icon={isCorrect ? <CheckCircleRoundedIcon /> : <CancelRoundedIcon />}
            label={isCorrect ? 'Correct' : 'Incorrect'}
            variant="outlined"
          />
        </Stack>

        <Typography fontWeight={800} variant="h6">
          {feedback.question}
        </Typography>

        <Stack direction={{ xs: 'column', sm: 'row' }} gap={3}>
          <AnswerLine label="Your Answer" value={feedback.selected_answer} />
          <AnswerLine label="Correct Answer" value={feedback.correct_answer} />
        </Stack>

        {feedback.explanation ? (
          <Box
            sx={{
              bgcolor: 'rgba(15, 23, 42, 0.04)',
              borderRadius: 2,
              p: 2,
            }}
          >
            <Typography color="text.secondary" fontWeight={700} variant="body2">
              Explanation
            </Typography>
            <Typography mt={0.5}>{feedback.explanation}</Typography>
          </Box>
        ) : null}
      </Stack>
    </Paper>
  );
}

export default QuestionReviewCard;
