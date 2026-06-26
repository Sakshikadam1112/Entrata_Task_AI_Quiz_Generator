import Button from '@mui/material/Button';
import CircularProgress from '@mui/material/CircularProgress';
import Dialog from '@mui/material/Dialog';
import DialogActions from '@mui/material/DialogActions';
import DialogContent from '@mui/material/DialogContent';
import DialogContentText from '@mui/material/DialogContentText';
import DialogTitle from '@mui/material/DialogTitle';

function SubmitConfirmationModal({ isSubmitting, onClose, onConfirm, open }) {
  return (
    <Dialog fullWidth maxWidth="xs" onClose={isSubmitting ? undefined : onClose} open={open}>
      <DialogTitle>Submit quiz?</DialogTitle>
      <DialogContent>
        <DialogContentText>
          Are you sure you want to submit your quiz? You won&apos;t be able to change your answers.
        </DialogContentText>
      </DialogContent>
      <DialogActions sx={{ p: 2, pt: 0 }}>
        <Button disabled={isSubmitting} onClick={onClose}>
          Cancel
        </Button>
        <Button
          disabled={isSubmitting}
          onClick={onConfirm}
          startIcon={isSubmitting ? <CircularProgress color="inherit" size={18} /> : null}
          variant="contained"
        >
          Submit
        </Button>
      </DialogActions>
    </Dialog>
  );
}

export default SubmitConfirmationModal;
