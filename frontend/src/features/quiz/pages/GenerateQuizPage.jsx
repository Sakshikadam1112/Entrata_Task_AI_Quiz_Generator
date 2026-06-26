import Grid from '@mui/material/Grid';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import PageContainer from '@/features/quiz/components/PageContainer';
import QuizGenerationLoader from '@/features/quiz/components/QuizGenerationLoader';
import TopicForm from '@/features/quiz/components/TopicForm';
import { useGenerateQuiz } from '@/features/quiz/hooks/useGenerateQuiz';

function GenerateQuizPage() {
  const generateQuiz = useGenerateQuiz();
  const isGenerating = generateQuiz.isPending;

  const handleSubmit = (values) => {
    generateQuiz.mutate({ topic: values.topic });
  };

  return (
    <PageContainer>
      <Grid container spacing={3}>
        <Grid size={{ xs: 12, md: 7 }}>
          <TopicForm disabled={isGenerating} isLoading={isGenerating} onSubmit={handleSubmit} />
        </Grid>
        <Grid size={{ xs: 12, md: 5 }}>
          <Stack gap={2}>
            {isGenerating ? <QuizGenerationLoader /> : null}
            <Paper
              variant="outlined"
              sx={{
                borderColor: 'rgba(15, 23, 42, 0.08)',
                borderRadius: 2,
                p: 3,
              }}
            >
              <Stack gap={1}>
                <Typography fontWeight={700}>What happens next?</Typography>
                <Typography color="text.secondary" variant="body2">
                  The generated quiz is saved locally for the attempt route, then you will be
                  redirected automatically.
                </Typography>
              </Stack>
            </Paper>
          </Stack>
        </Grid>
      </Grid>
    </PageContainer>
  );
}

export default GenerateQuizPage;
