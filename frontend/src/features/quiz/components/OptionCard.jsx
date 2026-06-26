import CheckCircleRoundedIcon from '@mui/icons-material/CheckCircleRounded';
import Box from '@mui/material/Box';
import ButtonBase from '@mui/material/ButtonBase';
import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';

function OptionCard({ label, onSelect, option, selected }) {
  return (
    <ButtonBase
      aria-label={`Option ${label}: ${option}`}
      aria-pressed={selected}
      onClick={() => onSelect(label)}
      sx={{
        borderRadius: 2,
        display: 'block',
        textAlign: 'left',
        width: '100%',
      }}
    >
      <Paper
        variant="outlined"
        sx={{
          alignItems: 'center',
          bgcolor: selected ? 'rgba(37, 99, 235, 0.08)' : 'background.paper',
          borderColor: selected ? 'primary.main' : 'rgba(15, 23, 42, 0.1)',
          borderRadius: 2,
          display: 'flex',
          gap: 2,
          minHeight: 72,
          p: 2,
          transition: 'border-color 160ms ease, box-shadow 160ms ease, transform 160ms ease',
          '&:hover': {
            borderColor: selected ? 'primary.main' : 'primary.light',
            boxShadow: '0 12px 28px rgba(37, 99, 235, 0.1)',
            transform: 'translateY(-1px)',
          },
        }}
      >
        <Box
          sx={{
            alignItems: 'center',
            bgcolor: selected ? 'primary.main' : 'rgba(15, 23, 42, 0.06)',
            borderRadius: 2,
            color: selected ? 'primary.contrastText' : 'text.primary',
            display: 'flex',
            flexShrink: 0,
            fontWeight: 800,
            height: 40,
            justifyContent: 'center',
            width: 40,
          }}
        >
          {label}
        </Box>
        <Typography sx={{ flex: 1 }}>{option}</Typography>
        {selected ? <CheckCircleRoundedIcon color="primary" /> : null}
      </Paper>
    </ButtonBase>
  );
}

export default OptionCard;
