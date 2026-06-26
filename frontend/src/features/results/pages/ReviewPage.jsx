import Skeleton from '@mui/material/Skeleton';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useParams } from 'react-router-dom';

import PageContainer from '@/features/quiz/components/PageContainer';
import EmptyResultState from '@/features/results/components/EmptyResultState';
import FeedbackCard from '@/features/results/components/FeedbackCard';
import PerformanceCard from '@/features/results/components/PerformanceCard';
import ResultActions from '@/features/results/components/ResultActions';
import { useQuizResult } from '@/features/results/hooks/useQuizResult';
import { normalizeResult } from '@/features/results/utils/resultSummary';

function ReviewSkeleton() {
  return (
    <PageContainer>
      <Skeleton height={48} variant="rounded" />
      <Skeleton height={240} variant="rounded" />
      <Skeleton height={180} variant="rounded" />
      <Skeleton height={180} variant="rounded" />
    </PageContainer>
  );
}

function ReviewPage() {
  const { attemptId } = useParams();
  const { data: result, isError, isLoading } = useQuizResult(attemptId);

  if (isLoading) {
    return <ReviewSkeleton />;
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
            Attempt Review
          </Typography>
          <Typography color="text.secondary">
            Detailed question analysis for attempt {attemptId}.
          </Typography>
        </Stack>
        <ResultActions />
      </Stack>

      <PerformanceCard
        correctAnswers={summary.correctAnswers}
        percentage={summary.percentage}
        score={summary.score}
        totalQuestions={summary.totalQuestions}
        wrongAnswers={summary.wrongAnswers}
      />

      <FeedbackCard feedback={summary.feedback} />
    </PageContainer>
  );
}

export default ReviewPage;
