# Tasks: Sprint 2 Configuration File and Mock Mode Control

**Input**: Design documents from `/specs/003-config-mock-mode/`  
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `contracts/`, `quickstart.md`

**Tests**: Sprint 2 includes focused automated tests for config loading and validation, plus manual verification updates in project documentation.

**Organization**: Tasks are grouped by user story so each story can be implemented, reviewed, and verified independently.

## Format: `[ID] [P?] [Story?] Description with file path`

- `[P]` indicates a task can run in parallel.
- `[Story]` is present only for user story phase tasks (`[US1]`, `[US2]`, `[US3]`).

## Phase 1: Setup (Project Initialization)

**Purpose**: Create the minimal Sprint 2 files needed for config loading without adding future-mode behavior.

- [x] T001 [P] Create default config file `config/default.json` with the five required Sprint 2 settings and beginner-safe mock values
- [x] T002 [P] Create config package marker `src/config/__init__.py` for Sprint 2 imports
- [x] T003 [P] Create config loader module `src/config/loader.py` with placeholder `ApplicationConfig` and load function signatures
- [x] T004 [P] Create Sprint 2 test file `tests/test_config_loader.py` with placeholder cases for valid, missing, and invalid config paths
- [x] T005 Update placeholder guidance in `src/config/README.md` to describe Sprint 2 config responsibilities and the `config/default.json` file location

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the shared config contract and startup boundary before user story implementation begins.

**CRITICAL**: Complete this phase before user story work.

- [x] T006 Implement `ApplicationConfig` parsing and required-field validation in `src/config/loader.py`
- [x] T007 Implement clear missing-file and invalid-value error messages in `src/config/loader.py` for unsupported mode, invalid units, bad coordinates, and non-positive refresh interval
- [x] T008 Add reusable temp-file helpers and JSON fixture builders in `tests/test_config_loader.py` for startup config scenarios
- [x] T009 Add baseline config edit-and-run instructions for `config/default.json` in `README.md`

**Checkpoint**: Config loading rules, error behavior, and beginner-facing file location are defined.

---

## Phase 3: User Story 1 - Load Basic Settings From a Config File (Priority: P1) 🎯 MVP

**Goal**: Start the app from a valid local config file while preserving the existing mock aircraft card.

**Independent Test**: Run `python -m src.app.main` with a valid `config/default.json` and confirm startup succeeds, mode is read from config, and the mock aircraft card still renders.

### Verification Tasks (US1)

- [x] T010 [US1] Implement valid-config load test in `tests/test_config_loader.py` covering mode, coordinates, display units, and refresh interval values
- [x] T011 [US1] Extend `tests/test_mock_aircraft_card.py` to verify `src/app/main.py` still returns the local mock payload when config mode is `mock`

### Implementation Tasks (US1)

- [x] T012 [US1] Finalize valid JSON config loading flow in `src/config/loader.py` using the committed `config/default.json` shape
- [x] T013 [US1] Wire `src/app/main.py` to load `config/default.json` before calling the existing mock payload path
- [x] T014 [US1] Update `src/app/main.py` so config-backed `mock` mode preserves the existing `render_aircraft_card` flow from `src/display/aircraft_card.py`
- [x] T015 [US1] Update `src/app/main.py` startup output to show config-backed mode information while preserving the visible `mock data` source label in the rendered card

**Checkpoint**: A valid local config file starts the app and the same mock card remains visible.

---

## Phase 4: User Story 2 - Handle Missing or Invalid Config Clearly (Priority: P2)

**Goal**: Make missing or invalid configuration failures obvious and beginner-friendly.

**Independent Test**: Remove or break `config/default.json`, run `python -m src.app.main`, and confirm the app follows the documented missing-file behavior or exits with a clear validation message.

### Verification Tasks (US2)

- [x] T016 [US2] Implement missing-config behavior test in `tests/test_config_loader.py`
- [x] T017 [US2] Implement invalid-config tests in `tests/test_config_loader.py` for unsupported mode, unsupported display units, out-of-range coordinates, and non-positive refresh interval

### Implementation Tasks (US2)

- [x] T018 [US2] Handle missing `config/default.json` in `src/app/main.py` using the documented missing-file behavior from `src/config/loader.py`
- [x] T019 [US2] Surface beginner-friendly validation failures from `src/app/main.py` using errors raised by `src/config/loader.py`
- [x] T020 [US2] Add manual invalid-config and missing-config verification steps in `README.md`

**Checkpoint**: Missing and invalid configuration states are easy to reproduce and explain.

---

## Phase 5: User Story 3 - Keep Config Logic Separate and Documented (Priority: P3)

**Goal**: Keep config loading isolated from display logic and make the new workflow understandable for a beginner.

**Independent Test**: Review the file layout and updated docs, then edit `config/default.json`, rerun the app, and confirm the steps are understandable without extra guidance.

### Verification Tasks (US3)

- [x] T021 [US3] Add file responsibility notes in `README.md` for `src/config/loader.py`, `src/app/main.py`, and `src/display/aircraft_card.py`
- [x] T022 [US3] Add Sprint 2 verification entry in `docs/sprint-log.md` with outcome notes for valid, missing, and invalid config runs

### Implementation Tasks (US3)

- [x] T023 [US3] Replace the placeholder `src/config/README.md` content with config location, field descriptions, and separation-of-concerns guidance
- [x] T024 [US3] Add beginner-friendly config editing walkthrough in `README.md` for `config/default.json` and `python -m src.app.main`

**Checkpoint**: Config logic stays under `src/config/`, startup stays under `src/app/`, display stays under `src/display/`, and the edit/run flow is documented.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final acceptance confirmation, verification logging, and scope guardrail review.

- [x] T025 [P] Run `tests/test_config_loader.py` and `tests/test_mock_aircraft_card.py`, then record final results in `docs/sprint-log.md`
- [x] T026 Verify Sprint 2 acceptance criteria in `specs/003-config-mock-mode/spec.md` against `config/default.json`, `src/config/loader.py`, `src/app/main.py`, and `README.md`
- [x] T027 [P] Confirm `src/app/main.py` and `src/config/loader.py` do not introduce hardware, live ADS-B, sample parsing, API, or map code paths

---

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1: Start immediately.
- Phase 2: Depends on Phase 1.
- Phase 3 (US1): Depends on Phase 2.
- Phase 4 (US2): Depends on US1 startup wiring.
- Phase 5 (US3): Depends on implemented config and startup flow details from US1 and US2.
- Phase 6: Depends on completion of all user stories.

### User Story Dependencies

- US1 (P1): MVP and first deliverable; establishes config-backed mock startup.
- US2 (P2): Depends on the US1 config path so missing and invalid cases can be validated against real startup behavior.
- US3 (P3): Depends on the implemented file boundaries and verification behavior from US1 and US2.

### Parallel Opportunities

- T001, T002, T003, and T004 can run in parallel in separate files.
- T021 and T022 can run in parallel in `README.md` and `docs/sprint-log.md`.
- T025 and T027 can run in parallel once implementation is complete.

---

## Parallel Example: User Story 1

```bash
Task: "Implement valid-config load test in tests/test_config_loader.py covering mode, coordinates, display units, and refresh interval values"
Task: "Extend tests/test_mock_aircraft_card.py to verify src/app/main.py still returns the local mock payload when config mode is mock"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational.
3. Complete Phase 3: User Story 1.
4. Stop and run the US1 verification tasks before proceeding.

### Incremental Delivery

1. Deliver config-backed mock startup in US1.
2. Add clear missing and invalid config behavior in US2.
3. Finish beginner-facing docs and file-boundary guidance in US3.
4. Perform final acceptance and scope checks in Phase 6.

### Done Conditions by Story

- US1 done: `config/default.json` is read at startup and the mock aircraft card still renders with `mock data` visible.
- US2 done: Missing and invalid config cases are covered by tests and produce clear startup behavior.
- US3 done: A beginner can locate the config file, edit one value, rerun the app, and understand which layer owns config vs startup vs display.