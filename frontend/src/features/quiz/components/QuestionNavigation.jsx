import CheckRoundedIcon from '@mui/icons-material/CheckRounded';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Stack from '@mui/material/Stack';
import Tooltip from '@mui/material/Tooltip';

function QuestionNavigation({ currentIndex, isAnswered, onJump, totalQuestions }) {
  return (
    <Stack direction="row" flexWrap="wrap" gap={1}>
      {Array.from({ length: totalQuestions }, (_, index) => {
        const current = index === currentIndex;
        const answered = isAnswered(index);

        return (
          <Tooltip
            key={index}
            title={answered ? `Question ${index + 1} answered` : `Question ${index + 1}`}
          >
            <Button
              aria-current={current ? 'step' : undefined}
              onClick={() => onJump(index)}
              size="small"
              sx={{
                borderRadius: 2,
                minWidth: 44,
              }}
              variant={current ? 'contained' : answered ? 'outlined' : 'text'}
            >
              <Box sx={{ alignItems: 'center', display: 'flex', gap: 0.5 }}>
                {answered ? <CheckRoundedIcon sx={{ fontSize: 16 }} /> : null}
                {index + 1}
              </Box>
            </Button>
          </Tooltip>
        );
      })}
    </Stack>
  );
}

export default QuestionNavigation;
