# Frontend — Vue 3 + TypeScript + daisyUI

```
frontend/
├── public/
│   └── favicon.svg
├── src/
│   ├── main.ts              # App entry point (creates Vue app)
│   ├── App.vue              # Root component (navbar + router outlet)
│   ├── style.css            # Tailwind + daisyUI imports
│   ├── router/
│   │   └── index.ts         # Route definitions
│   ├── views/
│   │   ├── HomeView.vue     # Landing page with feature cards
│   │   ├── WordView.vue     # Random word from backend
│   │   ├── TodoView.vue     # JSONPlaceholder fetch via backend
│   │   ├── FormView.vue     # POST form example
│   │   └── StatesView.vue   # Type-ahead autocomplete example
│   ├── components/
│   │   ├── NavBar.vue       # Top navigation bar
│   │   └── TypeAhead.vue    # Reusable autocomplete component
│   ├── composables/
│   │   └── useStates.ts     # Fetch & cache US states from backend
│   └── types/
│       └── state.ts         # TypeScript interfaces
├── index.html
├── vite.config.ts           # Vite config (Vue plugin, Tailwind, proxy)
├── tsconfig.json
└── package.json
```

## How it works

### Entry point — `main.ts`

Creates a Vue app, installs the router, and mounts it to the `#app` div
in `index.html`. The global CSS (`style.css`) is imported here — that's
what loads Tailwind and daisyUI.

### Router — `router/index.ts`

Maps URL paths to view components. To add a new page, import your view,
add an entry to the `routes` array, then add a `<RouterLink>` in the
navbar.

### Views — `views/`

Each view is a full page. They use the Composition API (`<script setup
lang="ts">`) and fetch data from the backend with `fetch()`. The Vite
dev server proxies `/api/*` to the backend, so you write relative URLs
like `fetch('/api/states')`.

### Components — `components/`

Reusable pieces. `TypeAhead.vue` is a good example of component design:

- It accepts data via `defineProps` (typed with TypeScript generics)
- It communicates changes via `defineEmits` (the `v-model` contract)
- It uses `computed` for client-side filtering
- It handles keyboard navigation and edge states (empty results)

### Composables — `composables/`

Functions that encapsulate stateful logic. `useStates.ts` shows the
pattern: it returns reactive refs (`states`, `loading`, `error`) and an
action (`fetchStates`) that a view can call in `onMounted`.

## Adding a new page

1. Create a file in `views/`, e.g. `views/AboutView.vue`.
2. Add the route in `router/index.ts`:

```ts
import AboutView from '../views/AboutView.vue'
// in the routes array:
{ path: '/about', name: 'About', component: AboutView }
```

3. Add a link in `components/NavBar.vue`:

```html
<li><RouterLink to="/about">About</RouterLink></li>
```

4. If the page needs backend data, add an endpoint in the backend's
   `routes.py`, then call `fetch('/api/your-endpoint')` from the view.

## daisyUI classes

This project uses daisyUI utility classes for styling instead of
writing custom CSS. Common classes used in the views:

- `card`, `card-body`, `card-title` — content containers
- `btn`, `btn-primary`, `btn-secondary`, `btn-accent` — buttons
- `alert`, `alert-success`, `alert-error`, `alert-info` — status boxes
- `badge`, `badge-outline`, `badge-success`, `badge-warning` — labels
- `input`, `input-bordered` — form inputs
- `loading`, `loading-spinner` — loading indicators
- `navbar`, `navbar-start`, `navbar-center`, `navbar-end` — navigation
- `hero`, `hero-content` — full-width banners

See the [daisyUI docs](https://daisyui.com/components/) for all available
components.
