import Chip from '@mui/material/Chip';
import Stack from '@mui/material/Stack';

const SUGGESTED_TOPICS = [
  'Machine Learning',
  'Neural Networks',
  'Artificial Intelligence',
  'World War II',
  'Photosynthesis',
  'Solar System',
  'Data Structures',
  'Operating Systems',
];

function TopicSuggestions({ disabled = false, onSelect, topics = SUGGESTED_TOPICS }) {
  return (
    <Stack direction="row" flexWrap="wrap" gap={1}>
      {topics.map((topic) => (
        <Chip
          clickable
          color="primary"
          disabled={disabled}
          key={topic}
          label={topic}
          onClick={() => onSelect(topic)}
          sx={{
            bgcolor: 'rgba(37, 99, 235, 0.08)',
            borderColor: 'rgba(37, 99, 235, 0.18)',
            fontWeight: 600,
            '&:hover': {
              bgcolor: 'rgba(37, 99, 235, 0.14)',
            },
          }}
          variant="outlined"
        />
      ))}
    </Stack>
  );
}

export default TopicSuggestions;
