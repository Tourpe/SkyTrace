# Implementation Plan: Sprint 2 Configuration File and Mock Mode Control

**Branch**: `003-config-mock-mode` | **Date**: 2026-05-12 | **Spec**: `/specs/003-config-mock-mode/spec.md`
**Input**: Feature specification from `/specs/003-config-mock-mode/spec.md`

## Summary

Add a small local configuration file and startup-time configuration loading while preserving the existing Sprint 1 mock aircraft card. Keep the feature narrow by loading only five basic settings, validating them at startup, keeping configuration logic inside `src/config/`, and updating beginner-friendly documentation.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: Python standard library only  
**Storage**: Local JSON configuration file on disk  
**Testing**: Lightweight automated tests plus manual verification steps  
**Target Platform**: Local development machine (macOS/Linux/Windows), no hardware required  
**Project Type**: Small local application slice extending the existing console-style mock card app  
**Performance Goals**: Startup-time config load should complete immediately for local runs  
**Constraints**: Preserve existing mock card, keep config separate from display logic, no hardware/network/API/map behavior, remain beginner-friendly  
**Scale/Scope**: One config file, one config loader, minimal startup integration, docs/test updates

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution file status:
- `.specify/memory/constitution.md` remains an unfilled template.

Interim governance source:
- `PROJECT_PRINCIPLES.md`

Gate evaluation (pre-design):
- Written spec and acceptance criteria present: PASS
- Mock mode must remain available: PASS
- Hardware assumptions prohibited unless explicit: PASS
- Configuration logic separate from display logic: PASS
- Small, functional, testable increment: PASS
- Documentation updates required: PASS

Post-design re-check:
- PASS. Planned structure and file boundaries preserve all active project principles.

## Project Structure

### Documentation (this feature)

```text
specs/003-config-mock-mode/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── sprint2-config-contract.md
└── tasks.md
```

### Source Code (repository root)

```text
config/
└── default.json           # local beginner-editable configuration file

src/
├── app/
│   └── main.py            # startup reads config before rendering mock card
├── config/
│   ├── README.md          # brief config location and purpose note
│   └── loader.py          # config loading + validation logic
└── display/
    └── aircraft_card.py   # preserved card rendering, no config parsing here

tests/
└── test_config_loader.py  # config validation and error-path checks

README.md                  # config location, settings, run/edit flow
docs/sprint-log.md         # Sprint 2 outcome entry
```

**Structure Decision**: Make the smallest change set that adds config loading without disturbing rendering behavior. Add one config file, one config loader module, minimal startup wiring, targeted tests, and documentation updates only.

## Minimal File Changes (Planned)

1. Create `config/default.json` with the five required settings.
2. Create `src/config/loader.py` to load and validate configuration.
3. Create `src/config/README.md` to explain config location and purpose.
4. Modify `src/app/main.py` to load config before rendering the mock card.
5. Preserve `src/display/aircraft_card.py` as display-only logic.
6. Add tests for valid, missing, and invalid configuration paths.
7. Update `README.md` and `docs/sprint-log.md`.

## Verification Strategy

- Automated: small config loader tests for success and validation failure paths.
- Manual: inspect config file, edit one value, rerun app, confirm card still renders or validation message is clear.
- Offline requirement: all checks must succeed with no hardware connected and no internet access.

## Out-of-Scope Enforcement

Sprint 2 explicitly excludes:
- live ADS-B reception
- USB receiver connection
- nearest-aircraft calculation
- real distance calculation
- sample ADS-B file parsing
- Raspberry Pi auto-start
- maps
- LED strip/ring behavior
- external APIs
- settings UI

## Complexity Tracking

No constitution violations requiring exceptions.
