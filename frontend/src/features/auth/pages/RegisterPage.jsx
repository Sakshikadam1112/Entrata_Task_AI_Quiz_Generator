import Link from '@mui/material/Link';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { Link as RouterLink } from 'react-router-dom';

import AuthCard from '@/features/auth/components/AuthCard';
import RegisterForm from '@/features/auth/components/RegisterForm';
import { useRegister } from '@/features/auth/hooks/useRegister';

function RegisterPage() {
  const registerMutation = useRegister();

  return (
    <AuthCard subtitle="Create your account to start building knowledge quizzes." title="Register">
      <RegisterForm
        isLoading={registerMutation.isPending}
        onSubmit={registerMutation.mutate}
      />
      <Stack alignItems="center">
        <Typography color="text.secondary" variant="body2">
          Already have an account?{' '}
          <Link component={RouterLink} to="/login" underline="hover">
            Login
          </Link>
        </Typography>
      </Stack>
    </AuthCard>
  );
}

export default RegisterPage;
