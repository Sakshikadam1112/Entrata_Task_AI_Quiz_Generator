import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';

import QuestionReviewCard from '@/features/results/components/QuestionReviewCard';

function FeedbackCard({ feedback = [] }) {
  return (
    <Stack gap={2}>
      <Stack gap={0.5}>
        <Typography component="h2" fontWeight={900} variant="h5">
          Question Feedback
        </Typography>
        <Typography color="text.secondary">Review each answer and explanation.</Typography>
      </Stack>
      {feedback.map((item, index) => (
        <QuestionReviewCard
          feedback={item}
          key={item.question_id || index}
          questionNumber={index + 1}
        />
      ))}
    </Stack>
  );
}

export default FeedbackCard;
