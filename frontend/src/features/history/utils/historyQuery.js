export const DEFAULT_HISTORY_LIMIT = 10;

export function getHistoryQuery(searchParams) {
  return {
    limit: Number(searchParams.get('limit')) || DEFAULT_HISTORY_LIMIT,
    page: Number(searchParams.get('page')) || 1,
    search: searchParams.get('search') || '',
    sort: searchParams.get('sort') || 'date_desc',
  };
}

export function buildHistoryParams(query) {
  const [sortField, sortOrder] = query.sort === 'score_desc'
    ? ['score', 'desc']
    : query.sort === 'score_asc'
      ? ['score', 'asc']
      : query.sort === 'date_asc'
        ? ['submitted_at', 'asc']
        : ['submitted_at', 'desc'];

  const params = {
    limit: query.limit,
    page: query.page,
    order: sortOrder,
    sort_by: sortField,
  };

  if (query.search) {
    params.topic = query.search;
  }

  return params;
}
