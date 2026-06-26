import DashboardRoundedIcon from '@mui/icons-material/DashboardRounded';
import HistoryRoundedIcon from '@mui/icons-material/HistoryRounded';
import ReplayRoundedIcon from '@mui/icons-material/ReplayRounded';
import Button from '@mui/material/Button';
import Stack from '@mui/material/Stack';
import { useNavigate } from 'react-router-dom';

function ResultActions() {
  const navigate = useNavigate();

  return (
    <Stack direction={{ xs: 'column', sm: 'row' }} gap={1.5}>
      <Button
        onClick={() => navigate('/quiz/generate')}
        startIcon={<ReplayRoundedIcon />}
        variant="contained"
      >
        Generate New Quiz
      </Button>
      <Button
        onClick={() => navigate('/history')}
        startIcon={<HistoryRoundedIcon />}
        variant="outlined"
      >
        View History
      </Button>
      <Button
        onClick={() => navigate('/dashboard')}
        startIcon={<DashboardRoundedIcon />}
        variant="text"
      >
        Back to Dashboard
      </Button>
    </Stack>
  );
}

export default ResultActions;
