import AutoAwesomeRoundedIcon from '@mui/icons-material/AutoAwesomeRounded';
import Button from '@mui/material/Button';
import Grid from '@mui/material/Grid';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { useEffect, useMemo, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';

import DeleteConfirmationModal from '@/features/history/components/DeleteConfirmationModal';
import EmptyHistoryState from '@/features/history/components/EmptyHistoryState';
import FilterBar from '@/features/history/components/FilterBar';
import HistoryTable from '@/features/history/components/HistoryTable';
import PaginationBar from '@/features/history/components/PaginationBar';
import RecentAttemptsCard from '@/features/history/components/RecentAttemptsCard';
import StatisticsCards from '@/features/history/components/StatisticsCards';
import { useDeleteAttempt } from '@/features/history/hooks/useDeleteAttempt';
import { useQuizHistory } from '@/features/history/hooks/useQuizHistory';
import { useQuizStatistics } from '@/features/history/hooks/useQuizStatistics';
import { DEFAULT_HISTORY_LIMIT, getHistoryQuery } from '@/features/history/utils/historyQuery';
import PageContainer from '@/features/quiz/components/PageContainer';
import { useDebounce } from '@/hooks/useDebounce';

function setQueryValue(nextParams, key, value) {
  if (!value || (key === 'page' && Number(value) === 1)) {
    nextParams.delete(key);
    return;
  }

  nextParams.set(key, String(value));
}

function HistoryPage() {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const query = useMemo(() => getHistoryQuery(searchParams), [searchParams]);
  const [searchText, setSearchText] = useState(query.search);
  const [attemptToDelete, setAttemptToDelete] = useState(null);
  const debouncedSearch = useDebounce(searchText, 350);

  const historyQuery = useQuizHistory(query);
  const statisticsQuery = useQuizStatistics();
  const deleteAttempt = useDeleteAttempt();

  const history = historyQuery.data || {};
  const attempts = history.items || [];
  const pagination = history.pagination || {
    limit: query.limit,
    page: query.page,
    pages: 1,
    total: 0,
  };

  useEffect(() => {
    setSearchText(query.search);
  }, [query.search]);

  useEffect(() => {
    if (debouncedSearch === query.search) {
      return;
    }

    setSearchParams((current) => {
      const nextParams = new URLSearchParams(current);
      setQueryValue(nextParams, 'search', debouncedSearch.trim());
      nextParams.delete('page');
      return nextParams;
    });
  }, [debouncedSearch, query.search, setSearchParams]);

  const handleSortChange = (sort) => {
    setSearchParams((current) => {
      const nextParams = new URLSearchParams(current);
      setQueryValue(nextParams, 'sort', sort);
      nextParams.delete('page');
      return nextParams;
    });
  };

  const handlePageChange = (page) => {
    setSearchParams((current) => {
      const nextParams = new URLSearchParams(current);
      setQueryValue(nextParams, 'page', page);
      setQueryValue(nextParams, 'limit', query.limit || DEFAULT_HISTORY_LIMIT);
      return nextParams;
    });
  };

  const handleReview = (attempt) => {
    navigate(`/history/${attempt.attempt_id}`);
  };

  const handleConfirmDelete = () => {
    if (!attemptToDelete) {
      return;
    }

    deleteAttempt.mutate(attemptToDelete.attempt_id, {
      onSuccess: () => setAttemptToDelete(null),
    });
  };

  const hasAttempts = attempts.length > 0;
  const isHistoryLoading = historyQuery.isLoading || historyQuery.isFetching;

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
            Quiz History
          </Typography>
          <Typography color="text.secondary">
            Search attempts, review past answers, and track performance over time.
          </Typography>
        </Stack>
        <Button
          onClick={() => navigate('/quiz/generate')}
          startIcon={<AutoAwesomeRoundedIcon />}
          variant="contained"
        >
          Generate Quiz
        </Button>
      </Stack>

      <StatisticsCards
        isLoading={statisticsQuery.isLoading}
        statistics={statisticsQuery.data}
      />

      <Grid container spacing={3}>
        <Grid size={{ xs: 12, lg: 8 }}>
          <Stack gap={2}>
            <FilterBar
              onSearchChange={setSearchText}
              onSortChange={handleSortChange}
              search={searchText}
              sort={query.sort}
            />

            {!isHistoryLoading && !hasAttempts ? (
              <EmptyHistoryState />
            ) : (
              <>
                <HistoryTable
                  attempts={attempts}
                  isLoading={isHistoryLoading}
                  onDelete={setAttemptToDelete}
                  onReview={handleReview}
                />
                <PaginationBar onPageChange={handlePageChange} pagination={pagination} />
              </>
            )}
          </Stack>
        </Grid>

        <Grid size={{ xs: 12, lg: 4 }}>
          <RecentAttemptsCard
            attempts={attempts}
            isLoading={isHistoryLoading}
            statistics={statisticsQuery.data}
          />
        </Grid>
      </Grid>

      <DeleteConfirmationModal
        isDeleting={deleteAttempt.isPending}
        onClose={() => setAttemptToDelete(null)}
        onConfirm={handleConfirmDelete}
        open={Boolean(attemptToDelete)}
      />
    </PageContainer>
  );
}

export default HistoryPage;
