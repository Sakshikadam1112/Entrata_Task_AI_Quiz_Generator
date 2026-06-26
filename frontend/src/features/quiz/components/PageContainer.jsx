import Box from '@mui/material/Box';

function PageContainer({ children, ...props }) {
  return (
    <Box
      {...props}
      sx={{
        display: 'flex',
        flexDirection: 'column',
        gap: 3,
        ...props.sx,
      }}
    >
      {children}
    </Box>
  );
}

export default PageContainer;
