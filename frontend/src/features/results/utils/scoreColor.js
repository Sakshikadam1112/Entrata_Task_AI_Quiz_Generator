export function getScoreColor(percentage = 0) {
  if (percentage >= 80) {
    return 'success.main';
  }

  if (percentage >= 50) {
    return 'warning.main';
  }

  return 'error.main';
}
