import Grid from '@mui/material/Grid';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useMemo, useState } from 'react';
import toast from 'react-hot-toast';
import { useNavigate, useParams } from 'react-router-dom';

import EmptyQuizState from '@/features/quiz/components/EmptyQuizState';
import OptionCard from '@/features/quiz/components/OptionCard';
import PageContainer from '@/features/quiz/components/PageContainer';
import ProgressTracker from '@/features/quiz/components/ProgressTracker';
import QuestionCard from '@/features/quiz/components/QuestionCard';
import QuestionNavigation from '@/features/quiz/components/QuestionNavigation';
import QuizFooter from '@/features/quiz/components/QuizFooter';
import QuizHeader from '@/features/quiz/components/QuizHeader';
import SubmitConfirmationModal from '@/features/quiz/components/SubmitConfirmationModal';
import { useSubmitQuiz } from '@/features/quiz/hooks/useSubmitQuiz';
import { useQuizStore } from '@/store/quizStore';

const OPTION_LABELS = ['A', 'B', 'C', 'D'];

function getQuestionId(question, index) {
  return question?.question_id || `question-${index + 1}`;
}

function QuizPage() {
  const navigate = useNavigate();
  const { id: quizId } = useParams();
  const currentQuiz = useQuizStore((state) => state.currentQuiz);
  const submitQuiz = useSubmitQuiz();
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [confirmationOpen, setConfirmationOpen] = useState(false);

  const questions = useMemo(() => currentQuiz?.questions || [], [currentQuiz?.questions]);
  const totalQuestions = questions.length;
  const currentQuestion = questions[currentQuestionIndex];
  const currentQuestionId = currentQuestion
    ? getQuestionId(currentQuestion, currentQuestionIndex)
    : null;

  const answeredCount = useMemo(
    () => questions.filter((question, index) => selectedAnswers[getQuestionId(question, index)]).length,
    [questions, selectedAnswers],
  );

  const allAnswered = totalQuestions > 0 && answeredCount === totalQuestions;
  const progress = totalQuestions ? ((currentQuestionIndex + 1) / totalQuestions) * 100 : 0;

  const handleSelectAnswer = (answer) => {
    if (!currentQuestionId) {
      return;
    }

    setSelectedAnswers((answers) => ({
      ...answers,
      [currentQuestionId]: answer,
    }));
  };

  const handlePrevious = () => {
    setCurrentQuestionIndex((index) => Math.max(index - 1, 0));
  };

  const handleNext = () => {
    setCurrentQuestionIndex((index) => Math.min(index + 1, totalQuestions - 1));
  };

  const handleOpenConfirmation = () => {
    if (!allAnswered) {
      toast.error('Please answer all questions.');
      return;
    }

    setConfirmationOpen(true);
  };

  const handleSubmit = () => {
    const answers = questions.map((question, index) => {
      const questionId = getQuestionId(question, index);

      return {
        question_id: questionId,
        selected_answer: selectedAnswers[questionId],
      };
    });

    submitQuiz.mutate({
      quiz_id: currentQuiz.quiz_id,
      answers,
    });
  };

  const handleGenerate = () => {
    navigate('/quiz/generate');
  };

  if (!currentQuiz || currentQuiz.quiz_id !== quizId || totalQuestions === 0) {
    return (
      <PageContainer>
        <EmptyQuizState onGenerate={handleGenerate} />
      </PageContainer>
    );
  }

  return (
    <PageContainer>
      <QuizHeader
        answeredCount={answeredCount}
        topic={currentQuiz.topic || 'Quiz'}
        totalQuestions={totalQuestions}
      />

      <ProgressTracker
        currentQuestionNumber={currentQuestionIndex + 1}
        progress={progress}
        totalQuestions={totalQuestions}
      />

      <Grid container spacing={3}>
        <Grid size={{ xs: 12, md: 8 }}>
          <Stack gap={2.5}>
            <QuestionCard
              question={currentQuestion.question}
              questionNumber={currentQuestionIndex + 1}
            />
            <Stack gap={1.5}>
              {currentQuestion.options.map((option, index) => {
                const label = OPTION_LABELS[index] || String.fromCharCode(65 + index);

                return (
                  <OptionCard
                    key={`${currentQuestionId}-${label}`}
                    label={label}
                    onSelect={() => handleSelectAnswer(option)}
                    option={option}
                    selected={selectedAnswers[currentQuestionId] === option}
                  />
                );
              })}
            </Stack>
          </Stack>
        </Grid>

        <Grid size={{ xs: 12, md: 4 }}>
          <Paper
            variant="outlined"
            sx={{
              borderColor: 'rgba(15, 23, 42, 0.08)',
              borderRadius: 2,
              p: 2.5,
              position: { md: 'sticky' },
              top: { md: 88 },
            }}
          >
            <Stack gap={2}>
              <Stack gap={0.5}>
                <Typography fontWeight={800}>Questions</Typography>
                <Typography color="text.secondary" variant="body2">
                  Jump to any question.
                </Typography>
              </Stack>
              <QuestionNavigation
                currentIndex={currentQuestionIndex}
                isAnswered={(index) => Boolean(selectedAnswers[getQuestionId(questions[index], index)])}
                onJump={setCurrentQuestionIndex}
                totalQuestions={totalQuestions}
              />
            </Stack>
          </Paper>
        </Grid>
      </Grid>

      <QuizFooter
        allAnswered={allAnswered}
        isFirstQuestion={currentQuestionIndex === 0}
        isLastQuestion={currentQuestionIndex === totalQuestions - 1}
        isSubmitting={submitQuiz.isPending}
        onNext={handleNext}
        onPrevious={handlePrevious}
        onSubmit={handleOpenConfirmation}
      />

      <SubmitConfirmationModal
        isSubmitting={submitQuiz.isPending}
        onClose={() => setConfirmationOpen(false)}
        onConfirm={handleSubmit}
        open={confirmationOpen}
      />
    </PageContainer>
  );
}

export default QuizPage;
