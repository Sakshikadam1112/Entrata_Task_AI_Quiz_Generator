export function normalizeResult(result) {
  const feedback = result?.feedback || [];
  const score = Number(result?.score) || 0;
  const totalQuestions = Number(result?.total_questions) || feedback.length || 0;
  const percentage = Number(result?.percentage) || 0;
  const correctAnswers = feedback.filter((item) => item.is_correct).length || score;
  const wrongAnswers = Math.max(totalQuestions - correctAnswers, 0);

  return {
    correctAnswers,
    feedback,
    percentage,
    score,
    totalQuestions,
    wrongAnswers,
  };
}
