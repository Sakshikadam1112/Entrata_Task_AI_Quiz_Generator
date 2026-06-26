import AssessmentRoundedIcon from '@mui/icons-material/AssessmentRounded';
import Button from '@mui/material/Button';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useNavigate } from 'react-router-dom';

function EmptyResultState() {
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
        <AssessmentRoundedIcon color="primary" sx={{ fontSize: 48 }} />
        <Stack gap={0.75}>
          <Typography component="h1" fontWeight={900} variant="h4">
            Result not found.
          </Typography>
          <Typography color="text.secondary">
            The attempt may not exist or could not be loaded.
          </Typography>
        </Stack>
        <Button onClick={() => navigate('/dashboard')} variant="contained">
          Back to Dashboard
        </Button>
      </Stack>
    </Paper>
  );
}

export default EmptyResultState;
