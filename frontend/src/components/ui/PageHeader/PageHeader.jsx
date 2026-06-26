import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

function PageHeader({ title, subtitle, action }) {
  return (
    <Stack
      alignItems={{ xs: 'flex-start', sm: 'center' }}
      direction={{ xs: 'column', sm: 'row' }}
      gap={2}
      justifyContent="space-between"
      sx={{ mb: 3 }}
    >
      <Stack gap={0.5}>
        <Typography variant="h4">{title}</Typography>
        {subtitle ? (
          <Typography color="text.secondary" variant="body1">
            {subtitle}
          </Typography>
        ) : null}
      </Stack>
      {action}
    </Stack>
  );
}

export default PageHeader;
