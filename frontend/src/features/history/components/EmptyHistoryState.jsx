import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import Button from '@mui/material/Button';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useNavigate } from 'react-router-dom';

function EmptyHistoryState() {
  const navigate = useNavigate();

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
        <AutoAwesomeRoundedIcon color="primary" sx={{ fontSize: 48 }} />
        <Stack gap={0.75}>
          <Typography component="h2" fontWeight={900} variant="h4">
            No quiz attempts found.
          </Typography>
          <Typography color="text.secondary">Start by generating your first quiz.</Typography>
        </Stack>
        <Button onClick={() => navigate('/quiz/generate')} variant="contained">
          Generate Quiz
        </Button>
      </Stack>
    </Paper>
  );
}

export default EmptyHistoryState;
