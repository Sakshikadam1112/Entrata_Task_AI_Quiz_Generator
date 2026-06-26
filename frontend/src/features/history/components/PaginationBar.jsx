import Box from '@mui/material/Box';
import Pagination from '@mui/material/Pagination';
import Typography from '@mui/material/Typography';

function PaginationBar({ onPageChange, pagination }) {
  const page = pagination?.page || 1;
  const pages = pagination?.pages || 1;
  const total = pagination?.total || 0;

  if (pages <= 1 && total === 0) {
    return null;
  }

  return (
    <Box
      sx={{
        alignItems: { xs: 'flex-start', sm: 'center' },
        display: 'flex',
        flexDirection: { xs: 'column', sm: 'row' },
        gap: 2,
        justifyContent: 'space-between',
      }}
    >
      <Typography color="text.secondary" variant="body2">
        {total} total attempts
      </Typography>
      <Pagination
        color="primary"
        count={pages}
        onChange={(_, nextPage) => onPageChange(nextPage)}
        page={page}
        showFirstButton
        showLastButton
      />
    </Box>
  );
}

export default PaginationBar;
