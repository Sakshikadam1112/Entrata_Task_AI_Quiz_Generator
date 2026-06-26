import Link from '@mui/material/Link';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import { Link as RouterLink } from 'react-router-dom';

import AuthCard from '@/features/auth/components/AuthCard';
import LoginForm from '@/features/auth/components/LoginForm';
import { useLogin } from '@/features/auth/hooks/useLogin';

function LoginPage() {
  const loginMutation = useLogin();

  return (
    <AuthCard subtitle="Sign in to generate quizzes and review your progress." title="Login">
      <LoginForm isLoading={loginMutation.isPending} onSubmit={loginMutation.mutate} />
      <Stack alignItems="center">
        <Typography color="text.secondary" variant="body2">
          New here?{' '}
          <Link component={RouterLink} to="/register" underline="hover">
            Create an account
          </Link>
        </Typography>
      </Stack>
    </AuthCard>
  );
}

export default LoginPage;
