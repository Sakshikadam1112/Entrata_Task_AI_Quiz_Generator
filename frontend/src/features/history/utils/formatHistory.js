import dayjs from 'dayjs';

export function formatAttemptDate(value) {
  if (!value) {
    return 'Unknown date';
  }

  return dayjs(value).format('MMM D, YYYY h:mm A');
}

export function formatScore(attempt) {
  return `${attempt.score ?? 0} / ${attempt.total_questions ?? 0}`;
}
