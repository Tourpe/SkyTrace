# Contract: Sprint 0 Repository Baseline

## Purpose

Define the required repository artifacts and documentation expectations for Sprint 0.

## Required Artifacts

### Directories

- `docs/`
- `samples/adsb/`
- `src/app/`
- `src/display/`
- `src/adsb/`
- `src/config/`
- `src/hardware/`
- `tests/`

### Files

- `README.md`
- `docs/setup-notes.md`
- `docs/hardware-log.md`
- `docs/troubleshooting.md`
- `docs/sprint-log.md`
- `samples/adsb/README.md`
- `PROJECT_PRINCIPLES.md`

## Content Requirements

1. `README.md` must explain:
   - project purpose
   - Sprint 0 status
   - hardware-independent-first principle
   - future sprint organization
   - hardware testing documentation flow
2. `PROJECT_PRINCIPLES.md` must include all non-negotiable principles from the feature specification.
3. Documentation files in `docs/` must be beginner-friendly and template-oriented.
4. `samples/adsb/README.md` must clearly state sample ADS-B data is deferred to a later sprint.

## Verification Contract

1. Verification must be manual and executable in VS Code.
2. Verification must not require connected hardware.
3. Sprint 0 passes when all required artifacts exist and required content is present.

## Out-of-Scope Contract

Sprint 0 must not include:

- aircraft tracking implementation
- ADS-B device setup or decoding tools installation
- UI implementation
- configuration loading implementation
- live API integrations
- LED feature logic
- deployment/auto-start behavior
