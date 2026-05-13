# SkyTrace

SkyTrace is a home-built aircraft display system project developed step by step.
The long-term target is a Raspberry Pi connected to a display and an ADS-B USB
receiver, but this repository starts with a safe baseline that does not require
hardware.

## Sprint 1 Status

Sprint 1 delivers the first visible, working SkyTrace slice.

Current Sprint 1 feature:
- One static aircraft information card rendered from local mock data
- Explicit source label: `mock data`
- Startup logic under `src/app/`
- Display logic under `src/display/`

### Run Sprint 1 Locally

Requirements:
- Python 3.11 or newer

Command:

```bash
python -m src.app.main
```

Expected output:
- A header with `SkyTrace Sprint 1`
- A line showing `Mode: mock data`
- One aircraft card containing callsign, type (or N/A), altitude, speed,
  heading, distance, last updated time, and source label

### Verify Sprint 1 (Manual)

1. Open the repository in VS Code.
2. Run `python -m src.app.main`.
3. Confirm exactly one aircraft card is shown.
4. Confirm the card includes:
	- callsign or flight number
	- altitude
	- ground speed
	- heading or direction
	- distance from home
	- last updated time
	- source label `mock data`
5. Disable internet and run the same command again.
6. Confirm output is unchanged and still uses mock data.
7. Confirm no ADS-B hardware is connected and the feature still works.

### Sprint 1 File Responsibilities

- `src/app/main.py`: startup flow for Sprint 1
- `src/app/mock_aircraft_data.py`: local static mock aircraft payload
- `src/display/aircraft_card.py`: card rendering and display formatting

### Sprint 1 Out of Scope

- Live ADS-B reception
- USB receiver integration
- External APIs
- Maps
- Nearest-aircraft calculations
- Configuration loading system
- Raspberry Pi auto-start
- LED strip/ring behavior

## Sprint 0 Status

Sprint 0 is focused on repository setup and project baseline only.

Completed in Sprint 0:
- Baseline folder structure for docs, samples, source domains, and tests
- Documentation templates for setup, troubleshooting, hardware tests, and sprint logs
- Project principles for AI-assisted development

Not included in Sprint 0:
- Aircraft tracking
- UI implementation
- ADS-B hardware integration
- Configuration loading implementation
- Live API integration
- LED logic
- Deployment or auto-start behavior

## Hardware-Independent-First Principle

The app must work without hardware first.

Why this matters:
- It keeps early iterations testable on any development machine.
- It reduces risk while hardware knowledge is still forming.
- It allows mock-mode development before physical integration.

## How Future Sprints Work

Each sprint should deliver one functional and testable increment.

Workflow:
1. Write a feature specification first.
2. Define acceptance criteria and verification steps.
3. Implement only the scoped increment.
4. Record outcomes and open questions in sprint documentation.

See planning artifacts in:
- specs/001-setup-project-baseline/spec.md
- specs/001-setup-project-baseline/plan.md
- specs/001-setup-project-baseline/tasks.md
- specs/002-static-aircraft-card/spec.md
- specs/002-static-aircraft-card/plan.md
- specs/002-static-aircraft-card/tasks.md

## Repository Structure

- docs/: operational notes and templates
- samples/adsb/: placeholder for future sample ADS-B data
- src/app/: application orchestration layer placeholder
- src/display/: display layer placeholder
- src/adsb/: ADS-B domain placeholder
- src/config/: configuration layer placeholder
- src/hardware/: hardware integration boundary placeholder
- tests/: future automated/manual test assets

## Hardware Testing Documentation

When hardware testing begins in future sprints, use:
- docs/hardware-log.md for experiment records
- docs/setup-notes.md for environment/setup steps
- docs/troubleshooting.md for known issues and fixes

Always include:
- test conditions
- expected behavior
- actual behavior
- follow-up actions

## Manual Verification (Sprint 0)

You can validate Sprint 0 without connected hardware.

1. Open this repository in VS Code.
2. Confirm folders exist: docs/, samples/adsb/, src/*, tests/.
3. Read this README and confirm project purpose and Sprint 0 scope are clear.
4. Open docs/hardware-log.md and confirm it has a usable test template.
5. Open docs/sprint-log.md and confirm it has a usable sprint record template.
6. Confirm there is no runtime code requiring connected hardware.

## Suggested First Commit Message

chore: establish sprint 0 repository baseline and project principles