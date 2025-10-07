# Portfolio Platform (Flask API · Nuxt 3 Public · Vue 3 Admin)

A modern, maintainable portfolio platform using a Python backend and Vue-based frontends, designed for clean developer experience and scalable deployment.

## Goals
- **Separation of concerns**: Flask as API-only, Nuxt for public site, Vue 3 SPA for admin.
- **Great DX**: Dockerized local dev, clear conventions, strong tooling.
- **Scalability**: SSR/SSG for public performance and SEO; SPA for fast admin.

## Monorepo Layout (planned)
```
/ (repo root)
  PLAN.md
  README.md
  CHANGELOG.md
  docker-compose.yml            # added during scaffolding
  .env.example                  # added during scaffolding
  apps/
    api/                        # Flask API (SQLAlchemy, Alembic)
    web-public/                 # Nuxt 3 (SSR/SSG)
    admin/                      # Vue 3 SPA (Vite + Pinia + Element Plus/Naive UI)
  infra/                        # reverse proxy, db init, scripts
  docs/                         # additional docs & diagrams
  scripts/                      # ETL, seeders
```

## Tech Stack
- Backend: Flask, SQLAlchemy 2.x, Alembic, Marshmallow (or Pydantic), Flask-Smorest, JWT cookies
- Frontend (public): Nuxt 3 (SSR/SSG), Vue 3, TypeScript
- Frontend (admin): Vue 3, Vite, Pinia, Element Plus or Naive UI, TypeScript
- Data: Postgres, Redis, MinIO (S3-compatible), MailHog (dev)
- Tooling: Docker Compose, ESLint/Prettier, Ruff, pytest, Vitest, Playwright/Cypress

## Features (parity targets)
- Public JSON API at `/api/v1` for experiences, educations, certifications, projects, settings, appearance, templates
- Admin SPA for CRUD, media manager (presigned uploads), RBAC, activity log, ordering (drag-and-drop)
- OpenAPI documentation and response validation
- SEO-friendly public site: meta, OG, schema.org, sitemaps, ISR-like regeneration

## Local Development

### Prerequisites
- Docker Desktop
- Node.js 18+ (for local frontend development)
- Python 3.9+ (for local API development)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/portfolio-python-vue.js.git
   cd portfolio-python-vue.js
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start the application**
   ```bash
   docker compose up --build
   ```

4. **Access the applications**
   - Public site: http://localhost:8080/
   - Admin panel: http://localhost:8080/admin/
   - API Documentation: http://localhost:8080/api/docs
   - MailHog (Email testing): http://localhost:8026/
   - MinIO Console: http://localhost:9001 (if enabled)

### Testing

#### Running Tests

**Backend Tests:**
```bash
cd apps/api
pytest
```

**Frontend Tests (Admin):**
```bash
cd apps/admin
npm test
```

**End-to-End Tests:**
```bash
# Start the application first
docker compose up -d

# Run Playwright tests
cd tests/e2e
npm install
npx playwright test
```

#### API Testing

You can test the API endpoints using `curl` or tools like Postman:

```bash
# Health check
curl http://localhost:8080/api/v1/health

# Example API request
curl -X GET "http://localhost:8080/api/v1/your-endpoint" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### Debugging

To view logs for a specific service:
```bash
docker compose logs -f api      # API logs
docker compose logs -f admin    # Admin frontend logs
docker compose logs -f proxy    # Nginx logs
```

### DBeaver connection
- Host: `localhost`
- Port: `5432`
- DB: `app` (or value from `.env`)
- User/Password: from `.env`

## Security & Quality
- Cookie-based JWT, refresh rotation, CSRF protection for state-changing endpoints
- Strict CORS (whitelist public/admin origins)
- Rate limiting (IP and user), input validation, Problem+JSON errors
- Linting and tests required via pre-commit hooks and CI

## Testing Strategy
- API: pytest (unit/integration), DB fixtures, migration tests, contract tests
- Public/Admin: Vitest + Vue Test Utils (unit), Playwright/Cypress (e2e)

## Release & Versioning
- Conventional Commits
- Semantic versioning
- CHANGELOG maintained per release

## Roadmap Snapshot
- Scaffold monorepo and Docker Compose
- Baseline SQLAlchemy models and Alembic migration
- Implement `/api/v1` parity endpoints
- Nuxt public pages (SSR/SSG) with SEO
- Admin SPA CRUD + media manager + RBAC
- Performance, security, and observability pass

For detailed milestones and decisions, see `PLAN.md`.
