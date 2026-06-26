import { z } from 'zod';

export const generateQuizSchema = z.object({
  topic: z
    .string()
    .transform((value) => value.trim())
    .pipe(
      z
        .string()
        .min(3, 'Topic must be at least 3 characters')
        .max(100, 'Topic must be 100 characters or fewer'),
    ),
});
