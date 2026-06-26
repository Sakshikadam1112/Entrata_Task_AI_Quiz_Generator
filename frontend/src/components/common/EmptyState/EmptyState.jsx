import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function EmptyState({ title = 'No data found', description }) {
  return (
    <Stack alignItems="center" gap={1} sx={{ py: 6, textAlign: 'center' }}>
      <Typography variant="h6">{title}</Typography>
      {description ? (
        <Typography color="text.secondary" variant="body2">
          {description}
        </Typography>
      ) : null}
    </Stack>
  );
}

export default EmptyState;
