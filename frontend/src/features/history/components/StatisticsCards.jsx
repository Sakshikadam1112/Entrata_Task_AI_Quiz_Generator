import EmojiEventsRoundedIcon from '@mui/icons-material/EmojiEventsRounded';
import PercentRoundedIcon from '@mui/icons-material/PercentRounded';
import QuizRoundedIcon from '@mui/icons-material/QuizRounded';
import TrendingUpRoundedIcon from '@mui/icons-material/TrendingUpRounded';
import Grid from '@mui/material/Grid';

import DashboardStatsCard from '@/features/history/components/DashboardStatsCard';

function StatisticsCards({ isLoading = false, statistics }) {
  const stats = statistics || {};

  return (
    <Grid container spacing={2}>
      <Grid size={{ xs: 12, sm: 6, lg: 3 }}>
        <DashboardStatsCard
          icon={<QuizRoundedIcon />}
          isLoading={isLoading}
          label="Total Quizzes"
          value={stats.total_attempts ?? 0}
        />
      </Grid>
      <Grid size={{ xs: 12, sm: 6, lg: 3 }}>
        <DashboardStatsCard
          icon={<TrendingUpRoundedIcon />}
          isLoading={isLoading}
          label="Average Score"
          value={stats.average_score ?? 0}
        />
      </Grid>
      <Grid size={{ xs: 12, sm: 6, lg: 3 }}>
        <DashboardStatsCard
          icon={<EmojiEventsRoundedIcon />}
          isLoading={isLoading}
          label="Highest Score"
          value={stats.highest_score ?? 0}
        />
      </Grid>
      <Grid size={{ xs: 12, sm: 6, lg: 3 }}>
        <DashboardStatsCard
          icon={<PercentRoundedIcon />}
          isLoading={isLoading}
          label="Accuracy"
          value={`${stats.accuracy_percentage ?? 0}%`}
        />
      </Grid>
    </Grid>
  );
}

export default StatisticsCards;
