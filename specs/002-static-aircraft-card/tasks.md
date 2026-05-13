# Tasks: Sprint 1 Static Aircraft Card Using Mock Data

**Input**: Design documents from `/specs/002-static-aircraft-card/`  
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `contracts/`, `quickstart.md`

**Tests**: Sprint 1 includes verification tasks. Manual verification is required; a minimal smoke test is included.

**Organization**: Tasks are grouped by user story so each story can be implemented and reviewed independently.

## Format: `[ID] [P?] [Story?] Description with file path`

- `[P]` indicates a task can run in parallel.
- `[Story]` is present only for user story phase tasks (`[US1]`, `[US2]`, `[US3]`).

## Phase 1: Setup (Project Initialization)

**Purpose**: Create minimal Sprint 1 files and test scaffolding without introducing future features.

- [x] T001 Create Sprint 1 entrypoint file `src/app/main.py` with a minimal startup stub
- [x] T002 Create display rendering module `src/display/aircraft_card.py` with function stubs only
- [x] T003 [P] Create mock data module `src/app/mock_aircraft_data.py` with one static aircraft record placeholder
- [x] T004 [P] Create smoke test file `tests/test_mock_aircraft_card.py` with placeholder test cases

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish strict mock-mode boundaries and verification command path before user stories.

**CRITICAL**: Complete this phase before user story implementation.

- [x] T005 Add mock-mode constant and source label contract in `src/app/mock_aircraft_data.py` (must be `mock data`)
- [x] T006 Wire `src/app/main.py` to load data only from `src/app/mock_aircraft_data.py` (no hardware or API imports)
- [x] T007 Add guard comments in `src/display/aircraft_card.py` and `src/app/main.py` stating Sprint 1 excludes hardware and live APIs
- [x] T008 Define minimal run command in `README.md` for Sprint 1 local execution

**Checkpoint**: App startup path is mock-only and documented.

---

## Phase 3: User Story 1 - View One Aircraft Card (Priority: P1)

**Goal**: Render one readable aircraft card with all required fields from local mock data.

**Independent Test**: Run documented command and verify exactly one card is shown with all required fields.

### Verification Tasks (US1)

- [x] T009 [US1] Implement smoke test `test_renders_single_card_fields` in `tests/test_mock_aircraft_card.py` for required card fields
- [x] T010 [US1] Implement smoke test `test_data_source_is_mock_data` in `tests/test_mock_aircraft_card.py`

### Implementation Tasks (US1)

- [x] T011 [US1] Implement one complete `AircraftCardData` mock object in `src/app/mock_aircraft_data.py`
- [x] T012 [US1] Implement field formatting helpers in `src/display/aircraft_card.py` for altitude, speed, heading, distance, and updated time
- [x] T013 [US1] Implement card renderer function in `src/display/aircraft_card.py` to output one readable card block
- [x] T014 [US1] Implement startup flow in `src/app/main.py` to render exactly one card from mock data
- [x] T015 [US1] Add fallback display logic in `src/display/aircraft_card.py` for missing `aircraft_type`
- [x] T016 [US1] Add manual verification subsection for card field checklist in `README.md`

**Checkpoint**: One aircraft card is displayed locally with required fields and explicit `mock data` label.

---

## Phase 4: User Story 2 - Validate Hardware-Independent Operation (Priority: P2)

**Goal**: Ensure the feature runs offline with no hardware and no external APIs.

**Independent Test**: Run feature with internet disabled and no connected hardware; card still renders.

### Verification Tasks (US2)

- [x] T017 [US2] Add manual verification step in `README.md` to run with internet disabled and confirm success
- [x] T018 [US2] Add smoke test assertion in `tests/test_mock_aircraft_card.py` that startup path uses local mock module only

### Implementation Tasks (US2)

- [x] T019 [US2] Remove or prevent any non-local data access paths in `src/app/main.py` (no network, no hardware calls)
- [x] T020 [US2] Add explicit runtime message `Mode: mock data` in `src/app/main.py` output
- [x] T021 [US2] Add out-of-scope note in `README.md` confirming no ADS-B receiver, APIs, maps, or hardware setup in Sprint 1

**Checkpoint**: Feature is verifiably offline-safe and hardware-independent.

---

## Phase 5: User Story 3 - Beginner-Friendly Structure and Documentation (Priority: P3)

**Goal**: Keep code organization and documentation easy to follow for future sprint work.

**Independent Test**: A beginner can run command, locate startup/display files, and repeat verification without extra guidance.

### Verification Tasks (US3)

- [x] T022 [US3] Add clear file responsibility notes to `README.md` for `src/app/main.py`, `src/display/aircraft_card.py`, and `src/app/mock_aircraft_data.py`
- [x] T023 [US3] Add Sprint 1 verification summary entry in `docs/sprint-log.md`

### Implementation Tasks (US3)

- [x] T024 [US3] Add beginner-friendly module docstring and inline usage note in `src/app/main.py`
- [x] T025 [US3] Add beginner-friendly module docstring and card field explanation note in `src/display/aircraft_card.py`
- [x] T026 [US3] Update `README.md` with step-by-step run instructions and expected visible output description

**Checkpoint**: Documentation and source structure are understandable and repeatable by a beginner.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency pass and acceptance confirmation.

- [x] T027 [P] Run sprint smoke tests in `tests/test_mock_aircraft_card.py` and record results in `docs/sprint-log.md`
- [x] T028 Verify acceptance criteria mapping table in `docs/sprint-log.md` against `specs/002-static-aircraft-card/spec.md`
- [x] T029 [P] Perform final terminology consistency pass across `README.md`, `src/app/main.py`, and `src/display/aircraft_card.py`
- [x] T030 Confirm no future-feature code paths exist by reviewing `src/app/main.py` and `src/display/aircraft_card.py` for hardware/API/map references

---

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1: Start immediately.
- Phase 2: Depends on Phase 1.
- Phase 3 (US1): Depends on Phase 2.
- Phase 4 (US2): Depends on Phase 3 startup flow baseline.
- Phase 5 (US3): Depends on US1 implementation and US2 verification details.
- Phase 6: Depends on completion of all user stories.

### User Story Dependencies

- US1 (P1): MVP and required first visible slice.
- US2 (P2): Depends on US1 run path, then validates offline/hardware-free behavior.
- US3 (P3): Depends on implemented files from US1/US2 for documentation and clarity updates.

### Parallel Opportunities

- T003 and T004 can run in parallel in separate files.
- T022 and T023 can run in parallel documentation files.
- T027 and T029 can run in parallel once implementation is complete.

---

## Parallel Example: User Story 1

```bash
Task: "Implement one complete AircraftCardData mock object in src/app/mock_aircraft_data.py"
Task: "Implement field formatting helpers in src/display/aircraft_card.py"
Task: "Implement smoke tests in tests/test_mock_aircraft_card.py"
```

---

## Implementation Strategy

### MVP First

1. Complete Phase 1 and Phase 2.
2. Complete US1 tasks (Phase 3).
3. Run verification tasks T009-T010 and README checks.
4. Stop and confirm one-card mock output works before continuing.

### Incremental Delivery

1. Deliver visible card (US1).
2. Deliver offline/hardware-free validation (US2).
3. Deliver beginner-friendly docs and sprint log updates (US3).
4. Perform final cross-cutting validation (Phase 6).

### Done Conditions by Story

- US1 done: Exactly one readable card renders with all required fields and `mock data` source label.
- US2 done: Feature runs with no hardware and no internet requirement; no API/hardware calls are present.
- US3 done: README and sprint log allow a beginner to run and verify Sprint 1 independently.
