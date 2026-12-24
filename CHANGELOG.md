# Changelog

All notable changes follow Keep a Changelog and Semantic Versioning.

## [Unreleased]

## [0.1.2] - 2026-12-24
### Security
- POST routes now validate Origin and Sec-Fetch-Site on top of the Host
  check (anti CSRF and DNS rebinding from other sites open in the
  browser), require `Content-Type: application/json`, reject negative or
  oversized bodies instead of truncating them, and send CSP, frame-deny,
  no-referrer and no-store headers. Fixes `__version__` lagging behind
  the 0.1.1 tutorial release.

## [0.1.1] - 2026-12-24
### Added
- Full step-by-step tutorial in Portuguese at `docs/tutorial.md`: Windows
  installation, Smart App Control unblock steps, project workflow from idea
  to release, CLI examples, data location, honest limits and FAQ.
- README expanded with who it is for, how it works and FAQ, linking to the
  tutorial.

## [0.1.0] - 2026-12-24
### Added
- Local AI project studio with templates, PRD generation and prompt-pack export.
- Five agent roles, two-sprint task plan, kanban, logs, metrics and charts.
- Local-only web API, persistence, CLI and Windows double-click launcher.
- Test suite for core workflow, persistence, export and API.
