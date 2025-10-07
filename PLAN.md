# Migration Plan: Portfolio Platform → Flask API + Nuxt 3 Public + Vue 3 Admin

## Objectives
- **[parity]** Replicate the current Laravel (admin) + Next.js (public) behavior with a Python API and Vue-based frontends.
- **[DX]** Cleaner dev workflow using Docker Desktop and DBeaver.
- **[scalability]** Decouple API and clients, enable SSR/SSG on the public site, and keep admin as a fast SPA.

## Architecture Overview
- **[monorepo]**
  - `apps/api` — Flask REST API only, no server-side templates.
  - `apps/web-public` — Nuxt 3 (SSR/SSG) for public site.
  - `apps/admin` — Vue 3 SPA (Vite + Pinia + Element Plus or Naive UI).
  - `infra/` — Docker Compose, reverse proxy (Traefik or Nginx), Redis, Postgres, MinIO, MailHog.
  - `docs/` — Project docs and diagrams.
  - `scripts/` — ETL, data migration, seeding.

- **[services]**
  - Postgres (primary DB)
  - Redis (cache, rate limit, background jobs)
  - MinIO (S3-compatible object storage for media)
  - MailHog (local email sink)
  - Reverse proxy to route `/` → web-public, `/admin` → admin SPA, `/api` → Flask API

## Directory Structure (proposed)
```
/ (repo root)
  PLAN.md
  README.md
  CHANGELOG.md
  docker-compose.yml
  .env.example
  apps/
    api/
      src/
        app.py
        core/ (config, logging, security)
        auth/ (jwt, rbac)
        db/ (sqlalchemy models, alembic)
        modules/
          experiences/
          educations/
          projects/
          certifications/
          settings/
          appearance/
          templates/
          skills/
        schemas/ (marshmallow or pydantic schemas)
        routes/ (blueprints v1)
        tests/
    web-public/
      app/ (Nuxt 3 app directory)
      components/
      composables/
      pages/
      plugins/
      public/
      tests/
    admin/
      src/
      public/
      components/
      pages/
      stores/ (Pinia)
      router/
      tests/
  infra/
    nginx/ or traefik/
    sql/
    scripts/
```

## Tech Choices & Rationale
- **Flask** for minimal, flexible API, complemented by strong validation and documentation via Open API (Swagger UI/Redoc).
- **Nuxt 3** for SEO-friendly SSR/SSG public site.
- **Vue 3 SPA** for a responsive admin experience with Pinia and Vite.
- **Postgres** + **SQLAlchemy 2** + **Alembic** for reliable migrations.
- **MinIO** for S3-compatible media storage locally; easy swap to cloud object storage later.
- **Redis** for caching and rate limiting.

## API Surface (v1) — mapping from Laravel
Current Laravel routes in `routes/api.php`:
- `GET /api/v1/experiences` (+ `/current`, `/:id`)
- `GET /api/v1/educations` (+ `/current`, `/:id`)
- `GET /api/v1/certifications` (+ `/current`, `/:id`)
- `GET /api/v1/projects` (+ `/current`, `/:id`)
- `GET /api/v1/templates`
- `GET /api/v1/appearance`
- `GET /api/v1/settings` (+ `/current`, `/:id`)

Proposed API parity in Flask (Blueprint `v1`):
- Public, read-only endpoints mirror the above.
- Admin endpoints (authenticated) add full CRUD for the same resources.
- Consistent patterns: pagination, filtering, sorting, ETag/Last-Modified, Problem+JSON errors.

## Authentication & Authorization
- **Auth**: Cookie-based JWT (httpOnly cookies), refresh token rotation. CSRF protection via double-submit token.
- **RBAC**: Roles/permissions tables modeled after Spatie’s package. Decorators enforce route-level permissions.

## Data Model
Core entities and typical fields (based on Laravel models):
- `users` (id, name, email, password, ...)
- `skills` (id, name, slug)
- `experiences` (user_id, title, employment_type, company_name, is_current, start_date, end_date, location, location_type, description, profile_headline, media JSON, sort_order)
- `educations` (user_id, school, degree, field_of_study, start_date, end_date, is_current, grade, activities_and_societies, description, media JSON, sort_order)
- `projects` (...), `certifications` (...)
- `settings` (key/value or structured JSON), `appearance` (theme settings), `templates` (render options)
- Join tables: `experience_skills`, `education_skills`, `project_skills`
- Support tables: `roles`, `permissions`, `role_permissions`, `user_roles`
- Audit: `activity_log` (actor, entity, action, before/after snapshot)

Conventions:
- Soft delete via `deleted_at` or `is_deleted` with default scopes.
- Slugs via utility on create/update.
- Tags (if needed) via `tags` + `taggables` (polymorphic) or per-entity joins.

## Media Handling
- Store objects in MinIO buckets.
- Metadata in DB (owner entity, key, mime, size, alt text, ordering).
- Uploads via presigned URLs; references stored in respective entity rows or linking table.

## Validation & Docs
- Request/response schema validation (marshmallow or pydantic).
- Open API JSON at `/api/docs/openapi.json`; human docs via Swagger UI/Redoc.

## Frontends
- **Nuxt 3 (public)**: SSG for stable pages, SSR where personalization is required. Strong SEO (meta, OG, schema.org, sitemap, robots, canonical). Image optimization, code-splitting, prefetch.
- **Vue 3 Admin**: Element Plus or Naive UI, CRUD screens, forms with validation, drag-and-drop ordering, media manager using presigned uploads, activity logs viewer, route guards + RBAC-driven UI.

## Dev Environment (Docker + DBeaver)
- One `docker-compose.yml` spins up: `api`, `web-public`, `admin`, `postgres`, `redis`, `minio`, `mailhog`, `reverse-proxy`.
- Bind mounts for hot reload.
- DBeaver connects to Postgres with credentials in `.env`.

## Quality & Tooling
- Python: ruff, black (optional), mypy, pytest, coverage, pre-commit.
- JS/TS: ESLint, Prettier, Vitest, Playwright/Cypress.
- Git: Conventional Commits, protected `main`, required checks.

## Security & Performance
- Strict CORS by origin, HTTPS-only cookies, HSTS, CSP.
- Rate limiting (IP + user), input validation, output filtering.
- DB indices, pagination everywhere, avoid N+1 queries.
- Response compression, ETag/Last-Modified, CDN-ready cache headers.

## Observability
- Structured logging with request IDs, user IDs where applicable.
- Error tracking integration (server and frontends).
- Basic tracing hooks (request/DB/span timing) for bottlenecks.

## Migration & ETL
1) Export schema/data from current DB.
2) Map Eloquent models to SQLAlchemy models.
3) Transform media and tags/roles to new schema.
4) Load into Postgres; verify counts and referential integrity.
5) Snapshot API responses and compare against Laravel for parity.

## Phases & Deliverables
- Phase 0 (Inputs): schema/dump, media sample, route list.
- Phase 1 (Infra): monorepo scaffold, Docker Compose, healthcheck endpoints.
- Phase 2 (Data): SQLAlchemy models, Alembic baseline, seed data.
- Phase 3 (API parity): implement `/api/v1` endpoints, validation, docs.
- Phase 4 (Frontends): Nuxt public pages + Admin SPA CRUD, media manager.
- Phase 5 (Hardening): security, performance, accessibility, observability.
- Phase 6 (Cutover): ETL on real data, final validation, switch traffic.

## Risks & Mitigations
- Missing migrations/controllers from Laravel → request DB dump and verify models to avoid gaps.
- Media paths and access rules → presigned URL strategy and migration scripts.
- SEO differences between Next and Nuxt → sitemap, redirects, meta parity tests.

## Acceptance Criteria
- Docker `up` brings all services ready for development.
- Public site serves content with SSR/SSG and healthy SEO.
- Admin SPA supports full CRUD, media management, and RBAC.
- API provides documented, validated endpoints with testing and good error UX.
