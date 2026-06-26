import Button from '@mui/material/Button';
import CircularProgress from '@mui/material/CircularProgress';
import Dialog from '@mui/material/Dialog';
import DialogActions from '@mui/material/DialogActions';
import DialogContent from '@mui/material/DialogContent';
import DialogContentText from '@mui/material/DialogContentText';
import DialogTitle from '@mui/material/DialogTitle';

function DeleteConfirmationModal({ isDeleting, onClose, onConfirm, open }) {
  return (
    <Dialog fullWidth maxWidth="xs" onClose={isDeleting ? undefined : onClose} open={open}>
      <DialogTitle>Delete attempt?</DialogTitle>
      <DialogContent>
        <DialogContentText>
          Are you sure you want to delete this quiz attempt?
        </DialogContentText>
      </DialogContent>
      <DialogActions sx={{ p: 2, pt: 0 }}>
        <Button disabled={isDeleting} onClick={onClose}>
          Cancel
        </Button>
        <Button
          color="error"
          disabled={isDeleting}
          onClick={onConfirm}
          startIcon={isDeleting ? <CircularProgress color="inherit" size={18} /> : null}
          variant="contained"
        >
          Delete
        </Button>
      </DialogActions>
    </Dialog>
  );
}

export default DeleteConfirmationModal;
