# Tasks: Sprint 0 Repository Setup and Project Baseline

**Input**: Design documents from `/specs/001-setup-project-baseline/`  
**Prerequisites**: `plan.md` (required), `spec.md` (required), plus `research.md`, `data-model.md`, `contracts/`, `quickstart.md`

**Tests**: No automated tests are required for Sprint 0. Validation is manual and documentation-based.

**Organization**: Tasks are grouped by user story so each story can be implemented and verified independently.

## Format: `[ID] [P?] [Story?] Description`

- `[P]` means the task can run in parallel with other tasks that touch different files.
- `[Story]` is present only in user story phases (`[US1]`, `[US2]`, `[US3]`).
- Every task includes an exact file or folder path.

## Phase 1: Setup (Project Initialization)

**Purpose**: Create the baseline repository directories and placeholders with no feature implementation.

- [x] T001 Create documentation and sample directories at `docs/` and `samples/adsb/`
- [x] T002 Create source baseline directories at `src/app/`, `src/display/`, `src/adsb/`, `src/config/`, and `src/hardware/`
- [x] T003 Create future test directory at `tests/`
- [x] T004 Create placeholder file `samples/adsb/README.md` stating sample ADS-B data will be added in a later sprint

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish baseline governance and sprint-wide validation guidance before user story tasks.

**CRITICAL**: Complete this phase before starting user story phases.

- [x] T005 Create project principles file `PROJECT_PRINCIPLES.md` with all non-negotiable Sprint 0 rules from `spec.md`
- [x] T006 Add Sprint 0 manual verification checklist section to `README.md` that is executable without hardware
- [x] T007 Add Sprint boundary section to `README.md` explicitly listing out-of-scope items for Sprint 0

**Checkpoint**: Repository has governance + verification baseline and remains hardware-independent.

---

## Phase 3: User Story 1 - Establish a Safe Project Foundation (Priority: P1)

**Goal**: Make the repository purpose, Sprint 0 scope, and structure immediately understandable.

**Independent Test**: Open the repository in VS Code, review `README.md`, and confirm required folders exist without running code.

### Implementation Tasks

- [x] T008 [US1] Update project purpose and beginner-friendly context in `README.md`
- [x] T009 [US1] Add Sprint 0 status section in `README.md` describing what is delivered now
- [x] T010 [US1] Add hardware-independent-first principle section in `README.md` explaining why no hardware is required yet
- [x] T011 [US1] Add future sprint organization section in `README.md` describing feature-by-feature, spec-driven delivery
- [x] T012 [US1] Add hardware testing documentation flow section in `README.md` pointing to `docs/hardware-log.md` and `docs/setup-notes.md`
- [x] T013 [P] [US1] Create a placeholder README in `src/app/README.md` describing app-layer purpose and no-hardware Sprint 0 state
- [x] T014 [P] [US1] Create a placeholder README in `src/display/README.md` describing display-layer purpose and separation from hardware code
- [x] T015 [P] [US1] Create a placeholder README in `src/adsb/README.md` describing ADS-B domain placeholder status with no integration yet
- [x] T016 [P] [US1] Create a placeholder README in `src/config/README.md` noting config loading is intentionally deferred
- [x] T017 [P] [US1] Create a placeholder README in `src/hardware/README.md` describing hardware isolation boundary for future sprints

**Checkpoint**: User Story 1 is complete when a beginner can understand project purpose/scope from `README.md` and see a clear folder baseline.

---

## Phase 4: User Story 2 - Record Setup and Hardware Learning (Priority: P2)

**Goal**: Provide practical templates for setup notes, hardware experiments, troubleshooting, and sprint outcomes.

**Independent Test**: Open each file in `docs/` and confirm each template has clear sections for context, actions, outcomes, and follow-up notes.

### Implementation Tasks

- [x] T018 [US2] Create setup tracking template in `docs/setup-notes.md` with sections for prerequisites, steps taken, results, and next steps
- [x] T019 [US2] Create hardware experiment template in `docs/hardware-log.md` with sections for test conditions, expected behavior, actual behavior, and follow-up actions
- [x] T020 [US2] Create troubleshooting starter template in `docs/troubleshooting.md` with sections for symptoms, possible causes, attempted fixes, and resolution status
- [x] T021 [US2] Create sprint outcome template in `docs/sprint-log.md` with sections for sprint goal, completed work, manual verification evidence, and next sprint focus
- [x] T022 [US2] Add a short glossary block for beginner terms in `docs/setup-notes.md` (for Raspberry Pi, ADS-B, and antenna)

**Checkpoint**: User Story 2 is complete when each `docs/` file is usable as a fill-in template without prior hardware knowledge.

---

## Phase 5: User Story 3 - Constrain Future AI-Assisted Changes (Priority: P3)

**Goal**: Ensure future AI-generated changes stay aligned with specification, verification, hardware safety, and readability constraints.

**Independent Test**: Review `PROJECT_PRINCIPLES.md` and confirm every required rule from Sprint 0 appears explicitly and unambiguously.

### Implementation Tasks

- [x] T023 [US3] Add specification and acceptance-criteria rules to `PROJECT_PRINCIPLES.md` (every feature must have written spec and acceptance criteria)
- [x] T024 [US3] Add verification rule to `PROJECT_PRINCIPLES.md` (every feature must have automated tests or clear manual verification)
- [x] T025 [US3] Add hardware safety rules to `PROJECT_PRINCIPLES.md` (no assumed connected hardware unless explicit; mock mode remains available)
- [x] T026 [US3] Add architecture boundary rule to `PROJECT_PRINCIPLES.md` (hardware-specific logic isolated from app/display logic)
- [x] T027 [US3] Add readability and documentation maintenance rules to `PROJECT_PRINCIPLES.md` (favor simple code, keep docs updated, preserve beginner usability)

**Checkpoint**: User Story 3 is complete when principles fully constrain future AI-assisted work with no missing required rule.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency pass and sprint close-out documentation.

- [x] T028 [P] Verify cross-file consistency between `README.md`, `PROJECT_PRINCIPLES.md`, and `docs/*.md` for terminology and scope alignment
- [x] T029 Record Sprint 0 completion summary in `docs/sprint-log.md` using the new template
- [x] T030 Add suggested first commit message `chore: establish sprint 0 repository baseline and project principles` to `README.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- Phase 1 (Setup): no dependencies.
- Phase 2 (Foundational): depends on Phase 1.
- Phase 3 (US1): depends on Phase 2.
- Phase 4 (US2): depends on Phase 2.
- Phase 5 (US3): depends on Phase 2.
- Phase 6 (Polish): depends on completion of the desired user story phases.

### User Story Dependencies

- US1 (P1) is the MVP baseline and should be completed first for earliest value.
- US2 (P2) can proceed after Foundational and does not depend on US1 implementation details.
- US3 (P3) can proceed after Foundational and should align with US1/US2 terminology.

### Parallel Opportunities

- T013-T017 can run in parallel because they are separate files in different `src/` subfolders.
- T018-T022 can run in parallel where different docs files are edited independently.
- T023-T027 should run sequentially in one file (`PROJECT_PRINCIPLES.md`).
- T028 can run in parallel with sprint log drafting if ownership is split.

---

## Parallel Example: User Story 1

```bash
Task: "Create src/app/README.md"
Task: "Create src/display/README.md"
Task: "Create src/adsb/README.md"
Task: "Create src/config/README.md"
Task: "Create src/hardware/README.md"
```

---

## Implementation Strategy

### MVP First

1. Complete Phase 1 and Phase 2.
2. Complete Phase 3 (US1).
3. Validate the manual checks for folder structure and README clarity.
4. If validated, continue to US2 and US3.

### Incremental Delivery

1. Deliver US1 baseline readability and structure.
2. Deliver US2 documentation templates.
3. Deliver US3 project principles constraints.
4. Finish with Phase 6 consistency and sprint close-out.

### Done Conditions by Story

- US1 done: Required folders + README sections exist and are understandable to a beginner.
- US2 done: All required `docs/` templates exist with actionable sections.
- US3 done: `PROJECT_PRINCIPLES.md` includes all non-negotiable rules from Sprint 0.
