import MuiButton from '@mui/material/Button';

function Button({ children, ...props }) {
  return <MuiButton {...props}>{children}</MuiButton>;
}

export default Button;
