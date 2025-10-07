# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog and this project adheres to Semantic Versioning.

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2025-10-07
### Added
- Nginx reverse proxy configuration for routing `/api/` and `/admin/` paths
- TypeScript configuration for Vue 3 + Vite admin frontend
- Environment variable validation and type safety
- Comprehensive testing instructions in README
- API health check endpoint at `/api/v1/health`
- CORS configuration for development and production

### Changed
- Updated all services to use environment variables instead of hardcoded values
- Improved WebSocket support for Vite HMR behind Nginx
- Enhanced error handling and logging
- Optimized Docker build layers for faster builds
- Updated dependencies to latest stable versions

### Fixed
- Admin frontend routing with proper base URL
- API proxy configuration in Nginx
- TypeScript type definitions for Vite and Vue
- Environment variable loading in development and production
- Hot Module Replacement (HMR) in Docker environment

## [0.1.0] - 2025-10-07
### Added
- Project plan in `PLAN.md` covering architecture, data model, API, frontends, security, performance, and migration.
- `README.md` summarizing goals, stack, local development approach with Docker Desktop and DBeaver, testing strategy, and roadmap.
- Monorepo scaffold (`apps/api`, `apps/web-public`, `apps/admin`, `infra/`).
- `docker-compose.yml` with services: api, web-public, admin, postgres, redis, minio, mailhog, reverse-proxy.
- `.env.example` and service-specific env files.
- Baseline SQLAlchemy models and Alembic migration.
- API v1 parity endpoints and OpenAPI docs.
- Nuxt SSR/SSG public pages; Vue admin SPA CRUD and media manager.
