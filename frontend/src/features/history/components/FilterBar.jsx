import SearchRoundedIcon from '@mui/icons-material/SearchRounded';
import FormControl from '@mui/material/FormControl';
import InputAdornment from '@mui/material/InputAdornment';
import InputLabel from '@mui/material/InputLabel';
import MenuItem from '@mui/material/MenuItem';
import Paper from '@mui/material/Paper';
import Select from '@mui/material/Select';
import Stack from '@mui/material/Stack';
import TextField from '@mui/material/TextField';

const SORT_OPTIONS = [
  { label: 'Newest First', value: 'date_desc' },
  { label: 'Oldest First', value: 'date_asc' },
  { label: 'Highest Score', value: 'score_desc' },
  { label: 'Lowest Score', value: 'score_asc' },
];

function FilterBar({ onSearchChange, onSortChange, search, sort }) {
  return (
    <Paper
      variant="outlined"
      sx={{
        borderColor: 'rgba(15, 23, 42, 0.08)',
        borderRadius: 2,
        p: 2,
      }}
    >
      <Stack direction={{ xs: 'column', md: 'row' }} gap={2}>
        <TextField
          fullWidth
          label="Search by Topic"
          onChange={(event) => onSearchChange(event.target.value)}
          value={search}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchRoundedIcon color="action" />
              </InputAdornment>
            ),
          }}
        />
        <FormControl sx={{ minWidth: { xs: '100%', md: 220 } }}>
          <InputLabel id="history-sort-label">Sort</InputLabel>
          <Select
            label="Sort"
            labelId="history-sort-label"
            onChange={(event) => onSortChange(event.target.value)}
            value={sort}
          >
            {SORT_OPTIONS.map((option) => (
              <MenuItem key={option.value} value={option.value}>
                {option.label}
              </MenuItem>
            ))}
          </Select>
        </FormControl>
      </Stack>
    </Paper>
  );
}

export default FilterBar;
