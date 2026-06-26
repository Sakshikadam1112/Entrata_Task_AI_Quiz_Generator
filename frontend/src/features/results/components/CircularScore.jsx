import Box from '@mui/material/Box';
import CircularProgress from '@mui/material/CircularProgress';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import { getScoreColor } from '@/features/results/utils/scoreColor';

function CircularScore({ percentage = 0, score = 0, totalQuestions = 0 }) {
  const safePercentage = Math.max(0, Math.min(100, Number(percentage) || 0));
  const scoreColor = getScoreColor(safePercentage);

  return (
    <Box
      sx={{
        display: 'grid',
        height: 188,
        placeItems: 'center',
        position: 'relative',
        width: 188,
      }}
    >
      <CircularProgress
        size={188}
        thickness={4}
        value={100}
        variant="determinate"
        sx={{ color: 'rgba(15, 23, 42, 0.08)', gridArea: '1 / 1' }}
      />
      <CircularProgress
        size={188}
        thickness={4}
        value={safePercentage}
        variant="determinate"
        sx={{
          color: scoreColor,
          gridArea: '1 / 1',
          transform: 'rotate(-90deg)',
          '& .MuiCircularProgress-circle': {
            strokeLinecap: 'round',
            transition: 'stroke-dashoffset 700ms ease',
          },
        }}
      />
      <Stack alignItems="center" gridArea="1 / 1" spacing={0.5}>
        <Typography fontWeight={900} variant="h3">
          {score} / {totalQuestions}
        </Typography>
        <Typography color={scoreColor} fontWeight={800} variant="h5">
          {safePercentage}%
        </Typography>
      </Stack>
    </Box>
  );
}

export default CircularScore;
