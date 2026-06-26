export function formatPercentage(value) {
  return `${Number(value || 0).toFixed(2)}%`;
}

export function clamp(value, min, max) {
  return Math.min(Math.max(value, min), max);
}
