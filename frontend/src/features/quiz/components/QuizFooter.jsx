import Alert from '@mui/material/Alert';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';

function QuizFooter({
  allAnswered,
  isFirstQuestion,
  isLastQuestion,
  isSubmitting,
  onNext,
  onPrevious,
  onSubmit,
}) {
  return (
    <Paper
      elevation={0}
      sx={{
        bottom: 0,
        border: '1px solid rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: 2,
        position: 'sticky',
        zIndex: 2,
      }}
    >
      <Stack gap={1.5}>
        {!allAnswered ? <Alert severity="warning">Please answer all questions.</Alert> : null}
        <Box
          sx={{
            display: 'flex',
            gap: 1.5,
            justifyContent: 'space-between',
          }}
        >
          <Button disabled={isFirstQuestion || isSubmitting} onClick={onPrevious} variant="outlined">
            Previous
          </Button>
          <Stack direction="row" gap={1.5}>
            <Button disabled={isLastQuestion || isSubmitting} onClick={onNext} variant="outlined">
              Next
            </Button>
            <Button
              disabled={!allAnswered || isSubmitting}
              onClick={onSubmit}
              variant="contained"
            >
              Submit
            </Button>
          </Stack>
        </Box>
      </Stack>
    </Paper>
  );
}

export default QuizFooter;
