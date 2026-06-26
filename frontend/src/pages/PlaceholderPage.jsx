import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';

function PlaceholderPage({ title }) {
  return (
    <Paper sx={{ p: 3 }} variant="outlined">
      <Typography variant="h4">{title}</Typography>
    </Paper>
  );
}

export default PlaceholderPage;
