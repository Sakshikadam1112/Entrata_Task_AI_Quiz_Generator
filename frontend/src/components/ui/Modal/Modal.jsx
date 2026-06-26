import Box from '@mui/material/Box';
import MuiModal from '@mui/material/Modal';
import Paper from '@mui/material/Paper';

function Modal({ children, open, onClose }) {
  return (
    <MuiModal open={open} onClose={onClose}>
      <Box
        sx={{
          left: '50%',
          maxWidth: 520,
          position: 'absolute',
          top: '50%',
          transform: 'translate(-50%, -50%)',
          width: 'calc(100% - 32px)',
        }}
      >
        <Paper sx={{ p: 3 }}>{children}</Paper>
      </Box>
    </MuiModal>
  );
}

export default Modal;
