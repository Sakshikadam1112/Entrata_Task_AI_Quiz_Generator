import { zodResolver } from '@hookform/resolvers/zod';
import Stack from '@mui/material/Stack';
import { useForm } from 'react-hook-form';

import FormInput from '@/features/auth/components/FormInput';
import PasswordInput from '@/features/auth/components/PasswordInput';
import SubmitButton from '@/features/auth/components/SubmitButton';
import { registerSchema } from '@/features/auth/schemas/registerSchema';

function RegisterForm({ onSubmit, isLoading = false }) {
  const {
    formState: { errors },
    handleSubmit,
    register,
  } = useForm({
    defaultValues: {
      name: '',
      email: '',
      password: '',
      confirmPassword: '',
    },
    resolver: zodResolver(registerSchema),
  });

  return (
    <Stack component="form" gap={2.5} onSubmit={handleSubmit(onSubmit)}>
      <FormInput
        autoComplete="name"
        label="Name"
        {...register('name')}
        error={Boolean(errors.name)}
        helperText={errors.name?.message}
      />
      <FormInput
        autoComplete="email"
        label="Email"
        {...register('email')}
        error={Boolean(errors.email)}
        helperText={errors.email?.message}
      />
      <PasswordInput
        autoComplete="new-password"
        label="Password"
        {...register('password')}
        error={Boolean(errors.password)}
        helperText={errors.password?.message}
      />
      <PasswordInput
        autoComplete="new-password"
        label="Confirm Password"
        {...register('confirmPassword')}
        error={Boolean(errors.confirmPassword)}
        helperText={errors.confirmPassword?.message}
      />
      <SubmitButton loading={isLoading}>Register</SubmitButton>
    </Stack>
  );
}

export default RegisterForm;
