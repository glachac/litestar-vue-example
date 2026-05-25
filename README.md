# Litestar + Vue + TypeScript Example

Full-stack starter using Litestar (Python), Vue 3, TypeScript, Vite,
Tailwind CSS, and daisyUI.

## Run by hand

### Backend

```bash
cd backend
just run
# or manually:
uv sync
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

http://localhost:8000

### Frontend

```bash
cd frontend
npm install
npm run dev
```

http://localhost:5173

The Vite dev server proxies `/api/*` requests to the backend so you
don't need to worry about CORS during development.

## Run with Docker Compose

```bash
docker compose up --build
```

- Backend: http://localhost:8000
- Frontend: http://localhost:5173

In Docker mode the Vite proxy is configured to send `/api/*` requests to the
`backend` container via the Docker network.

---

- [How the backend works](backend/README.md)
- [How the frontend works](frontend/README.md)
