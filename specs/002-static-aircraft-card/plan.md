# Implementation Plan: Sprint 1 Static Aircraft Card Using Mock Data

**Branch**: `002-static-aircraft-card` | **Date**: 2026-05-12 | **Spec**: `/specs/002-static-aircraft-card/spec.md`
**Input**: Feature specification from `/specs/002-static-aircraft-card/spec.md`

## Summary

Deliver the first visible SkyTrace slice by rendering one static aircraft card from local mock data. Keep the feature deliberately small by limiting scope to one card, explicit mock-mode labeling, local startup entrypoint, and documentation updates. Exclude all hardware, network, and live-data integrations.

## Technical Context

**Language/Version**: Python 3.11+ (standard library only)  
**Primary Dependencies**: Existing standard library/runtime only unless current repo already defines a minimal app runtime  
**Storage**: N/A (in-memory static mock data only)  
**Testing**: Manual verification checklist in docs (optional lightweight automated smoke test may be added)  
**Target Platform**: Local development machine (macOS/Linux/Windows), no hardware required  
**Project Type**: Small local application slice (single-card UI/output)  
**Performance Goals**: Readable card should render quickly for local interactive use  
**Constraints**: No ADS-B hardware, no live APIs, no internet requirement, preserve mock mode, keep display and hardware logic separated  
**Scale/Scope**: Exactly one static aircraft card and associated docs updates

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution file status:
- `.specify/memory/constitution.md` remains an unfilled template.

Interim enforceable governance source:
- `PROJECT_PRINCIPLES.md` (project-specific and explicit).

Gate evaluation (pre-design):
- Spec-first and acceptance criteria required: PASS
- Mock mode must remain available and explicit: PASS
- No hardware assumptions unless explicitly scoped: PASS
- Display logic separated from hardware logic: PASS
- Verification must be provided (manual or automated): PASS
- Documentation update requirement: PASS

Post-design re-check:
- PASS. Planned artifacts and file placement preserve all gates.

## Project Structure

### Documentation (this feature)

```text
specs/002-static-aircraft-card/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── sprint1-mock-card-contract.md
└── tasks.md
```

### Source Code (repository root)

```text
src/
├── app/
│   └── [startup entrypoint file]
├── display/
│   └── [aircraft card rendering module]
└── adsb/
    └── [unchanged placeholders; no live integration]

docs/
└── sprint-log.md        # updated with Sprint 1 outcome

README.md                # updated run command and verification guidance
tests/
└── [optional smoke/manual verification notes]
```

**Structure Decision**: Keep changes minimal by modifying only startup/display/docs files needed for one static card. Do not introduce new hardware modules, API clients, map components, or configuration loaders.

## Minimal File Changes (Planned)

1. Create/modify startup logic file in `src/app/` to run Sprint 1 mock card.
2. Create/modify display rendering file in `src/display/` to present one readable aircraft card.
3. Create small local mock data definition (in app module or a single mock data file).
4. Update `README.md` with local start command and manual verification steps.
5. Update `docs/sprint-log.md` with Sprint 1 outcome notes.
6. Add optional minimal test or manual verification artifact under `tests/` only if it remains simple.

## Verification Strategy

- Primary: Manual verification (required and documented).
- Optional: Add one simple automated smoke test if low-overhead and consistent with chosen runtime.
- Offline requirement: Verification must succeed with internet disabled and no connected hardware.

## Out-of-Scope Enforcement

The plan explicitly excludes:
- Live ADS-B reception and USB receiver connection
- External APIs and internet-backed data
- Nearest-aircraft calculation
- Configuration loading system
- Raspberry Pi auto-start
- Maps and LED behaviors

## Complexity Tracking

No constitution violations requiring exceptions.
