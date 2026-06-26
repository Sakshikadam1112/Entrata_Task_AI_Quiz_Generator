import { zodResolver } from '@hookform/resolvers/zod';
import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import Alert from '@mui/material/Alert';
import Button from '@mui/material/Button';
import CircularProgress from '@mui/material/CircularProgress';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import TextField from '@mui/material/TextField';
import Typography from '@mui/material/Typography';
import { useForm } from 'react-hook-form';
import toast from 'react-hot-toast';

import TopicSuggestions from '@/features/quiz/components/TopicSuggestions';
import { generateQuizSchema } from '@/features/quiz/schemas/generateQuizSchema';

function TopicForm({ disabled = false, isLoading = false, onSubmit }) {
  const {
    formState: { errors },
    handleSubmit,
    register,
    setValue,
  } = useForm({
    defaultValues: {
      topic: '',
    },
    resolver: zodResolver(generateQuizSchema),
  });

  const handleInvalid = () => {
    toast.error('Please enter a valid topic.');
  };

  const handleTopicSelect = (topic) => {
    setValue('topic', topic, { shouldDirty: true, shouldValidate: true });
  };

  return (
    <Paper
      component="form"
      onSubmit={handleSubmit(onSubmit, handleInvalid)}
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: { xs: 2.5, md: 3 },
      }}
    >
      <Stack gap={3}>
        <Stack gap={0.75}>
          <Typography component="h1" fontWeight={800} variant="h4">
            Generate Quiz
          </Typography>
          <Typography color="text.secondary">
            Enter a topic and let the quiz builder prepare a fresh assessment.
          </Typography>
        </Stack>

        <TextField
          autoComplete="off"
          disabled={disabled}
          error={Boolean(errors.topic)}
          fullWidth
          helperText={errors.topic?.message || 'Examples: Photosynthesis, Neural Networks, Ancient Rome'}
          label="Topic"
          placeholder="Machine Learning"
          {...register('topic')}
        />

        {errors.topic ? <Alert severity="error">{errors.topic.message}</Alert> : null}

        <Stack gap={1.5}>
          <Typography fontWeight={700} variant="subtitle2">
            Suggested topics
          </Typography>
          <TopicSuggestions disabled={disabled} onSelect={handleTopicSelect} />
        </Stack>

        <Button
          disabled={disabled}
          size="large"
          startIcon={
            isLoading ? <CircularProgress color="inherit" size={18} /> : <AutoAwesomeRoundedIcon />
          }
          type="submit"
          variant="contained"
        >
          Generate Quiz
        </Button>
      </Stack>
    </Paper>
  );
}

export default TopicForm;
