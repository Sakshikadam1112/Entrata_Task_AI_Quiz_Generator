import TextField from '@mui/material/TextField';
import PropTypes from 'prop-types';

function FormInput({ error, helperText, ...props }) {
  return <TextField error={Boolean(error)} fullWidth helperText={helperText} {...props} />;
}

FormInput.propTypes = {
  error: PropTypes.bool,
  helperText: PropTypes.string,
};

export default FormInput;
