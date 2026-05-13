# Quickstart: Sprint 1 Static Aircraft Card (Mock Data Only)

This quickstart defines the minimum implementation and verification flow for Sprint 1.

## Objective

Render one readable aircraft information card using local mock data only.

## Minimal implementation targets

1. Add startup logic under `src/app/`.
2. Add card rendering logic under `src/display/`.
3. Keep one local mock aircraft data object in app/display scope.
4. Ensure rendered card includes:
   - callsign or flight number
   - aircraft type (if available)
   - altitude
   - ground speed
   - heading or direction
   - distance from home (mock)
   - last updated time
   - `mock data` label

## Hard constraints

- Do not connect to ADS-B receiver hardware.
- Do not call external or live APIs.
- Do not require internet access.
- Do not add maps, LED behavior, auto-start, or nearest-aircraft logic.

## Manual verification

1. Open repository in VS Code.
2. Run the documented start command from `README.md`.
3. Confirm exactly one aircraft card appears.
4. Confirm card shows all required fields.
5. Confirm the source label reads `mock data`.
6. Confirm feature works with no connected hardware and internet disabled.
7. Confirm documentation explains how to repeat the run.

## Documentation updates required

1. Update `README.md` with run command and mock-mode verification steps.
2. Update `docs/sprint-log.md` with Sprint 1 results and verification evidence.

## Suggested commit message after implementation

`feat: add sprint 1 static aircraft card in mock mode`
