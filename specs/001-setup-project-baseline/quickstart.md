# Quickstart: Implement Sprint 0 Repository Baseline

This quickstart explains exactly what to create for Sprint 0. No hardware is required.

## 1) Create folders

Create these folders at repository root:

- `docs/`
- `samples/adsb/`
- `src/app/`
- `src/display/`
- `src/adsb/`
- `src/config/`
- `src/hardware/`
- `tests/`

## 2) Create documentation files

Create and fill:

- `README.md`: project purpose, Sprint 0 status, hardware-independent-first principle, future sprint organization, and how to document hardware testing.
- `docs/setup-notes.md`: setup journal template.
- `docs/hardware-log.md`: hardware experiment template.
- `docs/troubleshooting.md`: troubleshooting starter sections.
- `docs/sprint-log.md`: sprint outcome template.
- `samples/adsb/README.md`: placeholder note for future sample ADS-B data.
- `PROJECT_PRINCIPLES.md`: non-negotiable project rules for AI-assisted development.

## 3) Keep sprint boundaries strict

Do not implement any of the following in Sprint 0:

- aircraft tracking
- ADS-B hardware/software integration
- UI implementation
- configuration loading logic
- live APIs
- LED logic
- deployment or auto-start setup

## 4) Manual verification steps

1. Open the repository in VS Code.
2. Confirm expected folders exist: `docs/`, `samples/adsb/`, `src/...`, `tests/`.
3. Open `README.md` and verify project purpose and Sprint 0 scope are understandable.
4. Open `docs/hardware-log.md` and verify it contains a usable hardware test template.
5. Open `docs/sprint-log.md` and verify it contains a usable sprint record template.
6. Confirm no files require connected hardware to validate Sprint 0.

## 5) Suggested first commit message

`chore: establish sprint 0 repository baseline and project principles`
