# Frontend

React frontend scaffold for the AI-Powered Knowledge Quiz Builder.

## Commands

```bash
npm install
npm run dev
npm run build
npm run lint
npm run format
```

## Folder Responsibilities

- `src/app` - App shell, providers, and React Query setup.
- `src/assets` - Static images, icons, fonts, and other bundled assets.
- `src/components/common` - Generic shared states such as loaders, errors, and empty states.
- `src/components/ui` - Small reusable UI primitives built on MUI.
- `src/components/layout` - Navigation, route guards, and page framing components.
- `src/features/auth` - Authentication feature module boundary.
- `src/features/quiz` - Quiz feature module boundary.
- `src/features/history` - History and review feature module boundary.
- `src/hooks` - Shared React hooks.
- `src/layouts` - Public and authenticated layout shells.
- `src/pages` - Route-level placeholder screens.
- `src/routes` - Route declarations and protected route handling.
- `src/services` - Axios client and future API wrappers.
- `src/store` - Zustand stores.
- `src/contexts` - React contexts for app-wide concerns.
- `src/constants` - Shared app constants.
- `src/utils` - Pure utility helpers and storage adapters.
- `src/theme` - MUI theme configuration.
- `src/types` - Shared type definitions if the app later adopts JSDoc or TypeScript.
- `src/styles` - Global styles loaded by the application entrypoint.

## Environment

Copy `.env.example` to `.env` and adjust values for your local backend.
