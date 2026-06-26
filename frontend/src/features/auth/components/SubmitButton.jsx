import Button from '@mui/material/Button';
import CircularProgress from '@mui/material/CircularProgress';
import PropTypes from 'prop-types';

function SubmitButton({ children, loading = false }) {
  return (
    <Button
      disabled={loading}
      fullWidth
      size="large"
      type="submit"
      variant="contained"
    >
      {loading ? <CircularProgress color="inherit" size={20} sx={{ mr: 1 }} /> : null}
      {children}
    </Button>
  );
}

SubmitButton.propTypes = {
  children: PropTypes.node.isRequired,
  loading: PropTypes.bool,
};

export default SubmitButton;
