import { zodResolver } from '@hookform/resolvers/zod';
import Stack from '@mui/material/Stack';
import { useForm } from 'react-hook-form';

import FormInput from '@/features/auth/components/FormInput';
import PasswordInput from '@/features/auth/components/PasswordInput';
import SubmitButton from '@/features/auth/components/SubmitButton';
import { loginSchema } from '@/features/auth/schemas/loginSchema';

function LoginForm({ onSubmit, isLoading = false }) {
  const {
    formState: { errors },
    handleSubmit,
    register,
  } = useForm({
    defaultValues: {
      email: '',
      password: '',
    },
    resolver: zodResolver(loginSchema),
  });

  return (
    <Stack component="form" gap={2.5} onSubmit={handleSubmit(onSubmit)}>
      <FormInput
        autoComplete="email"
        label="Email"
        {...register('email')}
        error={Boolean(errors.email)}
        helperText={errors.email?.message}
      />
      <PasswordInput
        autoComplete="current-password"
        label="Password"
        {...register('password')}
        error={Boolean(errors.password)}
        helperText={errors.password?.message}
      />
      <SubmitButton loading={isLoading}>Login</SubmitButton>
    </Stack>
  );
}

export default LoginForm;
