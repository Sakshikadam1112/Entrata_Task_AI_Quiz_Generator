import DeleteRoundedIcon from '@mui/icons-material/DeleteRounded';
import VisibilityRoundedIcon from '@mui/icons-material/VisibilityRounded';
import Button from '@mui/material/Button';
import Chip from '@mui/material/Chip';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import { formatAttemptDate, formatScore } from '@/features/history/utils/formatHistory';

function HistoryCard({ attempt, onDelete, onReview }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: 2,
      }}
    >
      <Stack gap={1.5}>
        <Stack direction="row" gap={1} justifyContent="space-between">
          <Typography fontWeight={900}>{attempt.topic || 'Untitled Quiz'}</Typography>
          <Chip color="primary" label={`${attempt.percentage ?? 0}%`} size="small" />
        </Stack>
        <Typography color="text.secondary" variant="body2">
          Score: {formatScore(attempt)}
        </Typography>
        <Typography color="text.secondary" variant="body2">
          {formatAttemptDate(attempt.submitted_at)}
        </Typography>
        <Stack direction="row" gap={1}>
          <Button
            onClick={() => onReview(attempt)}
            size="small"
            startIcon={<VisibilityRoundedIcon />}
            variant="contained"
          >
            View
          </Button>
          <Button
            color="error"
            onClick={() => onDelete(attempt)}
            size="small"
            startIcon={<DeleteRoundedIcon />}
            variant="outlined"
          >
            Delete
          </Button>
        </Stack>
      </Stack>
    </Paper>
  );
}

export default HistoryCard;
