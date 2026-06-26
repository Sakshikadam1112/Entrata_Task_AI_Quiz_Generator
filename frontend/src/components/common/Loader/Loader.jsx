import CircularProgress from '@mui/material/CircularProgress';
import Stack from '@mui/material/Stack';

function Loader({ label = 'Loading' }) {
  return (
    <Stack alignItems="center" gap={2} justifyContent="center" sx={{ py: 4 }}>
      <CircularProgress aria-label={label} />
    </Stack>
  );
}

export default Loader;
