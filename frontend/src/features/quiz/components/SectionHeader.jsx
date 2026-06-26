import Box from '@mui/material/Box';
import Typography from '@mui/material/Typography';

function SectionHeader({ action, description, title }) {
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
      <Box>
        <Typography component="h2" fontWeight={700} variant="h5">
          {title}
        </Typography>
        {description ? (
          <Typography color="text.secondary" mt={0.5} variant="body2">
            {description}
          </Typography>
        ) : null}
      </Box>
      {action}
    </Box>
  );
}

export default SectionHeader;
