import ArrowForwardRoundedIcon from '@mui/icons-material/ArrowForwardRounded';
import Box from '@mui/material/Box';
import ButtonBase from '@mui/material/ButtonBase';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function DashboardCard({ description, icon, onClick, title }) {
  const content = (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        height: '100%',
        overflow: 'hidden',
        p: 2.5,
        transition: 'border-color 160ms ease, box-shadow 160ms ease, transform 160ms ease',
        '&:hover': {
          borderColor: 'primary.light',
          boxShadow: '0 16px 40px rgba(37, 99, 235, 0.12)',
          transform: 'translateY(-2px)',
        },
      }}
    >
      <Stack gap={2}>
        <Box
          sx={{
            alignItems: 'center',
            bgcolor: 'rgba(37, 99, 235, 0.09)',
            borderRadius: 2,
            color: 'primary.main',
            display: 'flex',
            height: 44,
            justifyContent: 'center',
            width: 44,
          }}
        >
          {icon}
        </Box>
        <Box>
          <Typography fontWeight={700} variant="subtitle1">
            {title}
          </Typography>
          <Typography color="text.secondary" mt={0.5} variant="body2">
            {description}
          </Typography>
        </Box>
        <Box sx={{ color: 'primary.main', display: 'flex', justifyContent: 'flex-end' }}>
          <ArrowForwardRoundedIcon fontSize="small" />
        </Box>
      </Stack>
    </Paper>
  );

  if (!onClick) {
    return content;
  }

  return (
    <ButtonBase
      onClick={onClick}
      sx={{
        borderRadius: 2,
        display: 'block',
        height: '100%',
        textAlign: 'left',
        width: '100%',
      }}
    >
      {content}
    </ButtonBase>
  );
}

export default DashboardCard;
