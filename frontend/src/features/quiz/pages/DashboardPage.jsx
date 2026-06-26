import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import BarChartRoundedIcon from '@mui/icons-material/BarChartRounded';
import HistoryRoundedIcon from '@mui/icons-material/HistoryRounded';
import QuizRoundedIcon from '@mui/icons-material/QuizRounded';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import Grid from '@mui/material/Grid';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useNavigate } from 'react-router-dom';

import RecentAttemptsCard from '@/features/history/components/RecentAttemptsCard';
import StatisticsCards from '@/features/history/components/StatisticsCards';
import { useQuizHistory } from '@/features/history/hooks/useQuizHistory';
import { useQuizStatistics } from '@/features/history/hooks/useQuizStatistics';
import DashboardCard from '@/features/quiz/components/DashboardCard';
import PageContainer from '@/features/quiz/components/PageContainer';
import SectionHeader from '@/features/quiz/components/SectionHeader';
import { useAuthStore } from '@/store/authStore';

function getDisplayName(user) {
  return user?.name || user?.fullName || user?.email?.split('@')[0] || 'Learner';
}

function DashboardPage() {
  const navigate = useNavigate();
  const user = useAuthStore((state) => state.user);
  const displayName = getDisplayName(user);
  const statisticsQuery = useQuizStatistics();
  const historyQuery = useQuizHistory({
    limit: 5,
    page: 1,
    search: '',
    sort: 'date_desc',
  });
  const attempts = historyQuery.data?.items || [];

  const goToGenerate = () => navigate('/quiz/generate');
  const goToHistory = () => navigate('/history');

  return (
    <PageContainer>
      <Paper
        sx={{
          background:
            'linear-gradient(135deg, rgba(37, 99, 235, 0.98) 0%, rgba(15, 118, 110, 0.95) 100%)',
          borderRadius: 2,
          color: 'primary.contrastText',
          overflow: 'hidden',
          p: { xs: 3, md: 4 },
          position: 'relative',
        }}
      >
        <Box
          sx={{
            border: '1px solid rgba(255, 255, 255, 0.22)',
            borderRadius: '999px',
            bottom: -88,
            height: 220,
            position: 'absolute',
            right: -72,
            width: 220,
          }}
        />
        <Stack gap={2.5} maxWidth={680} position="relative">
          <Typography component="h1" fontWeight={800} variant="h3">
            Welcome back, {displayName}
          </Typography>
          <Typography sx={{ color: 'rgba(255, 255, 255, 0.84)' }}>
            Build focused quizzes from any topic, keep learning sessions moving, and return here
            for activity snapshots as the product grows.
          </Typography>
          <Button
            onClick={goToGenerate}
            startIcon={<AutoAwesomeRoundedIcon />}
            sx={{
              alignSelf: 'flex-start',
              bgcolor: 'common.white',
              color: 'primary.main',
              '&:hover': { bgcolor: 'rgba(255, 255, 255, 0.9)' },
            }}
            variant="contained"
          >
            Generate New Quiz
          </Button>
        </Stack>
      </Paper>

      <SectionHeader
        description="Your completed quiz attempts and scoring trends."
        title="Statistics"
      />
      <StatisticsCards
        isLoading={statisticsQuery.isLoading}
        statistics={statisticsQuery.data}
      />

      <SectionHeader
        description="Jump into the most common quiz workflows."
        title="Quick Actions"
      />
      <Grid container spacing={2}>
        <Grid size={{ xs: 12, md: 4 }}>
          <DashboardCard
            description="Create questions from a topic in seconds."
            icon={<QuizRoundedIcon />}
            onClick={goToGenerate}
            title="Generate Quiz"
          />
        </Grid>
        <Grid size={{ xs: 12, md: 4 }}>
          <DashboardCard
            description="Review previous quiz sessions when history is connected."
            icon={<HistoryRoundedIcon />}
            onClick={goToHistory}
            title="Quiz History"
          />
        </Grid>
        <Grid size={{ xs: 12, md: 4 }}>
          <DashboardCard
            description="Track accuracy and progress once attempts are available."
            icon={<BarChartRoundedIcon />}
            title="View Statistics"
          />
        </Grid>
      </Grid>

      <SectionHeader
        description="Completed attempts appear here after you submit a quiz."
        title="Recent Attempts"
      />
      {attempts.length > 0 || historyQuery.isLoading ? (
        <RecentAttemptsCard
          attempts={attempts}
          isLoading={historyQuery.isLoading}
          statistics={statisticsQuery.data}
        />
      ) : (
        <Paper
          variant="outlined"
          sx={{
            borderColor: 'rgba(15, 23, 42, 0.08)',
            borderRadius: 2,
            p: 3,
          }}
        >
          <Stack alignItems="center" gap={1.5} py={3} textAlign="center">
            <HistoryRoundedIcon color="primary" />
            <Typography fontWeight={700}>No recent attempts yet</Typography>
            <Typography color="text.secondary" maxWidth={460} variant="body2">
              Generate a quiz, answer every question, and submit it to update this dashboard.
            </Typography>
          </Stack>
        </Paper>
      )}
    </PageContainer>
  );
}

export default DashboardPage;
