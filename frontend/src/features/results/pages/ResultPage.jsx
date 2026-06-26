import Grid from '@mui/material/Grid';
import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useParams } from 'react-router-dom';

import PageContainer from '@/features/quiz/components/PageContainer';
import EmptyResultState from '@/features/results/components/EmptyResultState';
import FeedbackCard from '@/features/results/components/FeedbackCard';
import PerformanceCard from '@/features/results/components/PerformanceCard';
import ResultActions from '@/features/results/components/ResultActions';
import ScoreCard from '@/features/results/components/ScoreCard';
import { useQuizResult } from '@/features/results/hooks/useQuizResult';
import { normalizeResult } from '@/features/results/utils/resultSummary';

function ResultSkeleton() {
  return (
    <PageContainer>
      <Skeleton height={48} variant="rounded" />
      <Grid container spacing={3}>
        <Grid size={{ xs: 12, md: 4 }}>
          <Skeleton height={340} variant="rounded" />
        </Grid>
        <Grid size={{ xs: 12, md: 8 }}>
          <Skeleton height={340} variant="rounded" />
        </Grid>
      </Grid>
      <Skeleton height={180} variant="rounded" />
      <Skeleton height={180} variant="rounded" />
    </PageContainer>
  );
}

function ResultPage() {
  const { attemptId } = useParams();
  const { data: result, isError, isLoading } = useQuizResult(attemptId);

  if (isLoading) {
    return <ResultSkeleton />;
  }

  if (isError || !result) {
    return (
      <PageContainer>
        <EmptyResultState />
      </PageContainer>
    );
  }

  const summary = normalizeResult(result);

  return (
    <PageContainer>
      <Stack
        alignItems={{ xs: 'flex-start', md: 'center' }}
        direction={{ xs: 'column', md: 'row' }}
        gap={2}
        justifyContent="space-between"
      >
        <Stack gap={0.5}>
          <Typography component="h1" fontWeight={900} variant="h4">
            Quiz Results
          </Typography>
          <Typography color="text.secondary">Attempt ID: {attemptId}</Typography>
        </Stack>
        <ResultActions />
      </Stack>

      <Grid container spacing={3}>
        <Grid size={{ xs: 12, md: 4 }}>
          <ScoreCard
            percentage={summary.percentage}
            score={summary.score}
            totalQuestions={summary.totalQuestions}
          />
        </Grid>
        <Grid size={{ xs: 12, md: 8 }}>
          <PerformanceCard
            correctAnswers={summary.correctAnswers}
            percentage={summary.percentage}
            score={summary.score}
            totalQuestions={summary.totalQuestions}
            wrongAnswers={summary.wrongAnswers}
          />
        </Grid>
      </Grid>

      <FeedbackCard feedback={summary.feedback} />
    </PageContainer>
  );
}

export default ResultPage;
