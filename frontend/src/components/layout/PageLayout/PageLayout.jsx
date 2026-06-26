import Box from '@mui/material/Box';
import Container from '@mui/material/Container';

function PageLayout({ children }) {
  return (
    <Box component="main" sx={{ flex: 1, minWidth: 0, py: 4 }}>
      <Container maxWidth="lg">{children}</Container>
    </Box>
  );
}

export default PageLayout;
