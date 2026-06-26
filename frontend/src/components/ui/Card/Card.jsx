import MuiCard from '@mui/material/Card';
import CardContent from '@mui/material/CardContent';

function Card({ children, ...props }) {
  return (
    <MuiCard variant="outlined" {...props}>
      <CardContent>{children}</CardContent>
    </MuiCard>
  );
}

export default Card;
