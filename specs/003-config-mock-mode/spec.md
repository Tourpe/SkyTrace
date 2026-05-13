# Feature Specification: Sprint 2 Configuration File and Mock Mode Control

**Feature Branch**: `003-config-mock-mode`  
**Created**: 2026-05-12  
**Status**: Draft  
**Input**: User description: "Feature: Sprint 2 — configuration file and mock mode control"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Load Basic Settings From a Config File (Priority: P1)

As the project owner, I can start the application and have it read basic settings from a local configuration file so future sprints can change operating values without editing source code.

**Why this priority**: Configuration loading is the smallest next functional step that supports future extensibility while preserving the working mock card.

**Independent Test**: Can be tested by inspecting the config file, running the app, and confirming the application starts successfully using values from that file.

**Acceptance Scenarios**:

1. **Given** a valid local config file exists, **When** the user starts the app, **Then** the application reads mode, home latitude, home longitude, display units, and refresh interval from that file.
2. **Given** the valid config file sets mode to `mock`, **When** the app starts, **Then** the existing mock aircraft card still displays.

---

### User Story 2 - Handle Missing or Invalid Config Clearly (Priority: P2)

As the project owner, I can understand configuration problems through clear, beginner-friendly feedback so I can correct the file without guessing.

**Why this priority**: Good validation prevents setup confusion and keeps the project beginner-friendly.

**Independent Test**: Can be tested by temporarily removing or breaking the config file and confirming the app either uses documented safe defaults or exits with a clear validation message.

**Acceptance Scenarios**:

1. **Given** the config file is missing, **When** the user starts the app, **Then** the app either uses documented safe defaults or fails with a clear, beginner-friendly error message.
2. **Given** the config file is invalid, **When** the user starts the app, **Then** the app fails with a clear, beginner-friendly validation message.

---

### User Story 3 - Keep Config Logic Separate and Documented (Priority: P3)

As the project owner, I can see configuration loading kept separate from display logic and I can read simple documentation about where the config file lives and how to edit it.

**Why this priority**: Separation of concerns and documentation are project rules that support future growth.

**Independent Test**: Can be tested by reviewing project structure and following the documented steps to edit configuration and rerun the app.

**Acceptance Scenarios**:

1. **Given** the implementation files, **When** the user reviews the code structure, **Then** configuration logic is under `src/config/`, startup remains under `src/app/`, and display rendering remains under `src/display/`.
2. **Given** `README.md` or another project doc, **When** the user reads the configuration guidance, **Then** they can locate the config file, understand each setting, edit a value, and rerun the app.

### Edge Cases

- What happens when `display units` contains an unsupported value?
- What happens when `refresh interval` is zero, negative, or not a number?
- What happens when latitude or longitude is missing or outside a valid range?
- What happens when mode is present but not one of the supported values for this sprint?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The application MUST start locally without requiring connected hardware.
- **FR-002**: The application MUST read configuration from a local config file during startup.
- **FR-003**: The config file MUST include mode, home latitude, home longitude, display units, and refresh interval in seconds.
- **FR-004**: The application MUST preserve the existing mock aircraft card behavior when mode is set to `mock`.
- **FR-005**: The displayed card MUST continue to indicate the data source is `mock data`.
- **FR-006**: If the config file is missing, the application MUST either use documented safe defaults or fail with a clear, beginner-friendly error message.
- **FR-007**: If the config file is invalid, the application MUST fail with a clear, beginner-friendly error message.
- **FR-008**: Configuration logic MUST remain separate from display logic.
- **FR-009**: Configuration loading MUST be placed under `src/config/`.
- **FR-010**: Startup logic MUST remain under `src/app/`.
- **FR-011**: Display rendering MUST remain under `src/display/`.
- **FR-012**: Sprint 2 implementation MUST NOT use ADS-B hardware, live APIs, maps, or internet access.
- **FR-013**: Documentation MUST explain where the config file is located and briefly explain each setting.
- **FR-014**: Documentation MUST explain how to run the app after editing the configuration.
- **FR-015**: `docs/sprint-log.md` MUST include the Sprint 2 outcome.
- **FR-016**: The feature MUST include automated tests or clear manual verification steps.
- **FR-017**: Sprint 2 scope MUST exclude live ADS-B reception, USB receiver connection, nearest-aircraft calculation, real distance calculation, sample ADS-B file parsing, Raspberry Pi auto-start, LED behavior, maps, external APIs, and a settings UI.

### Key Entities *(include if feature involves data)*

- **ApplicationConfig**: A local configuration record containing mode, home latitude, home longitude, display units, and refresh interval values used during startup.
- **ConfigValidationResult**: A startup-time outcome indicating the config is valid, missing with fallback handling, or invalid with a user-facing error.
- **MockModeState**: A runtime state indicating the app is operating in mock mode and continues to render the static aircraft card.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A new contributor can locate and understand the config file in under 5 minutes using project documentation only.
- **SC-002**: The app starts successfully from a valid local config file and still displays the mock aircraft card.
- **SC-003**: Invalid configuration is rejected with a clear error message that identifies the problem without requiring hardware knowledge.
- **SC-004**: Editing at least one config value and rerunning the app remains possible without changing source code.
- **SC-005**: Code structure review confirms configuration, startup, and display responsibilities remain separated.

## Assumptions

- Sprint 1 mock aircraft card remains the visible output in Sprint 2.
- Mode support in Sprint 2 only needs to function for `mock`, even if future modes are planned.
- A simple local file format is sufficient for this sprint.
- Manual verification is acceptable if clearly documented and repeatable.
- Real distance calculation and live data integration remain deferred to later sprints.
