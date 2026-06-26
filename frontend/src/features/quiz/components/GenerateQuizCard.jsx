import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function GenerateQuizCard({ onGenerate }) {
  return (
    <Paper
      sx={{
        background:
          'linear-gradient(135deg, rgba(37, 99, 235, 0.96) 0%, rgba(15, 118, 110, 0.94) 100%)',
        borderRadius: 2,
        color: 'primary.contrastText',
        overflow: 'hidden',
        p: { xs: 3, md: 4 },
        position: 'relative',
      }}
    >
      <Box
        sx={{
          border: '1px solid rgba(255, 255, 255, 0.22)',
          borderRadius: '999px',
          height: 180,
          position: 'absolute',
          right: -56,
          top: -72,
          width: 180,
        }}
      />
      <Stack gap={2.5} maxWidth={520} position="relative">
        <Box
          sx={{
            alignItems: 'center',
            bgcolor: 'rgba(255, 255, 255, 0.16)',
            borderRadius: 2,
            display: 'flex',
            height: 48,
            justifyContent: 'center',
            width: 48,
          }}
        >
          <AutoAwesomeRoundedIcon />
        </Box>
        <Box>
          <Typography component="h2" fontWeight={800} variant="h4">
            Generate a new quiz
          </Typography>
          <Typography mt={1} sx={{ color: 'rgba(255, 255, 255, 0.82)' }}>
            Turn any topic into a ready-to-attempt knowledge quiz with AI-generated questions.
          </Typography>
        </Box>
        <Button
          color="inherit"
          onClick={onGenerate}
          startIcon={<AutoAwesomeRoundedIcon />}
          sx={{
            alignSelf: 'flex-start',
            bgcolor: 'common.white',
            color: 'primary.main',
            '&:hover': { bgcolor: 'rgba(255, 255, 255, 0.9)' },
          }}
          variant="contained"
        >
          Generate New Quiz
        </Button>
      </Stack>
    </Paper>
  );
}

export default GenerateQuizCard;
