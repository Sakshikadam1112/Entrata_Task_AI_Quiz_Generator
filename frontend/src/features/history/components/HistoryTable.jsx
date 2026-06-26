import DeleteRoundedIcon from '@mui/icons-material/DeleteRounded';
import VisibilityRoundedIcon from '@mui/icons-material/VisibilityRounded';
import Box from '@mui/material/Box';
import Chip from '@mui/material/Chip';
import IconButton from '@mui/material/IconButton';
import Paper from '@mui/material/Paper';
import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Table from '@mui/material/Table';
import TableBody from '@mui/material/TableBody';
import TableCell from '@mui/material/TableCell';
import TableContainer from '@mui/material/TableContainer';
import TableHead from '@mui/material/TableHead';
import TableRow from '@mui/material/TableRow';
import Tooltip from '@mui/material/Tooltip';
import Typography from '@mui/material/Typography';

import HistoryCard from '@/features/history/components/HistoryCard';
import { formatAttemptDate, formatScore } from '@/features/history/utils/formatHistory';

function TableSkeleton() {
  return (
    <Paper variant="outlined" sx={{ borderColor: 'rgba(15, 23, 42, 0.08)', borderRadius: 2 }}>
      <Stack gap={1} p={2}>
        {Array.from({ length: 5 }, (_, index) => (
          <Skeleton height={48} key={index} variant="rounded" />
        ))}
      </Stack>
    </Paper>
  );
}

function HistoryTable({ attempts = [], isLoading = false, onDelete, onReview }) {
  if (isLoading) {
    return <TableSkeleton />;
  }

  return (
    <>
      <TableContainer
        component={Paper}
        variant="outlined"
        sx={{
          borderColor: 'rgba(15, 23, 42, 0.08)',
          borderRadius: 2,
          display: { xs: 'none', md: 'block' },
        }}
      >
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Topic</TableCell>
              <TableCell>Score</TableCell>
              <TableCell>Percentage</TableCell>
              <TableCell>Date</TableCell>
              <TableCell align="right">Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {attempts.map((attempt) => (
              <TableRow
                hover
                key={attempt.attempt_id}
                sx={{ '&:last-child td, &:last-child th': { border: 0 } }}
              >
                <TableCell>
                  <Typography fontWeight={800}>{attempt.topic || 'Untitled Quiz'}</Typography>
                </TableCell>
                <TableCell>{formatScore(attempt)}</TableCell>
                <TableCell>
                  <Chip color="primary" label={`${attempt.percentage ?? 0}%`} size="small" />
                </TableCell>
                <TableCell>{formatAttemptDate(attempt.submitted_at)}</TableCell>
                <TableCell align="right">
                  <Tooltip title="Review attempt">
                    <IconButton color="primary" onClick={() => onReview(attempt)}>
                      <VisibilityRoundedIcon />
                    </IconButton>
                  </Tooltip>
                  <Tooltip title="Delete attempt">
                    <IconButton color="error" onClick={() => onDelete(attempt)}>
                      <DeleteRoundedIcon />
                    </IconButton>
                  </Tooltip>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Box sx={{ display: { xs: 'block', md: 'none' } }}>
        <Stack gap={1.5}>
          {attempts.map((attempt) => (
            <HistoryCard
              attempt={attempt}
              key={attempt.attempt_id}
              onDelete={onDelete}
              onReview={onReview}
            />
          ))}
        </Stack>
      </Box>
    </>
  );
}

export default HistoryTable;
