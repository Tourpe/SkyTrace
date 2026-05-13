# Feature Specification: Sprint 1 Static Aircraft Card Using Mock Data

**Feature Branch**: `002-static-aircraft-card`  
**Created**: 2026-05-12  
**Status**: Draft  
**Input**: User description: "Feature: Sprint 1 — static aircraft card using mock data"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - View One Aircraft Card (Priority: P1)

As the project owner, I can start the app locally and see one readable aircraft information card using mock data so I can validate the first visible SkyTrace slice.

**Why this priority**: This is the first functional product outcome and validates the display concept before any hardware integration.

**Independent Test**: Can be fully tested by running the documented start command locally and visually confirming one card renders with all required fields.

**Acceptance Scenarios**:

1. **Given** the project is opened locally with no connected hardware, **When** the user runs the documented start command, **Then** the application starts and displays one aircraft card.
2. **Given** the card is displayed, **When** the user reads the card content, **Then** it shows callsign, aircraft type when available, altitude, ground speed, heading, distance from home, last updated time, and data source label set to "mock data".

---

### User Story 2 - Validate Hardware-Independent Operation (Priority: P2)

As the project owner, I can verify this feature does not use ADS-B hardware, external APIs, or internet access so development remains safe and repeatable in mock mode.

**Why this priority**: Hardware-independent operation is a non-negotiable project principle and reduces setup risk.

**Independent Test**: Can be fully tested by running the feature offline with no connected receiver or antenna and confirming the card still renders using mock values.

**Acceptance Scenarios**:

1. **Given** no ADS-B receiver is connected and internet is unavailable, **When** the app is started, **Then** the aircraft card still displays using local mock data.
2. **Given** Sprint 1 implementation files, **When** the user reviews the feature behavior, **Then** there is no required connection to USB receiver hardware and no live API dependency.

---

### User Story 3 - Follow Beginner-Friendly Structure and Documentation (Priority: P3)

As the project owner, I can quickly understand where startup and display logic live and how to run and verify the feature so future sprint work remains clear and maintainable.

**Why this priority**: Clear structure and documentation are required for iterative AI-assisted development.

**Independent Test**: Can be tested by reviewing source organization and docs, then reproducing the feature run using written instructions only.

**Acceptance Scenarios**:

1. **Given** Sprint 1 source files, **When** the user inspects project structure, **Then** display logic is under `src/display/` and startup logic is under `src/app/`.
2. **Given** project documentation, **When** the user follows run and verification guidance, **Then** they can repeat the Sprint 1 test and confirm mock data mode.

### Edge Cases

- What happens when aircraft type is unavailable in mock input data?
- What happens when one or more display fields in mock data are empty or zero?
- What happens when the last-updated timestamp in mock data is stale?
- What happens if a user expects multiple cards but Sprint 1 scope is only one card?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The application MUST start locally without requiring connected Raspberry Pi hardware, ADS-B receiver hardware, antenna hardware, or internet access.
- **FR-002**: The application MUST display exactly one static aircraft information card in Sprint 1.
- **FR-003**: The card MUST include a callsign or flight number field.
- **FR-004**: The card MUST include aircraft type when that value is available in the mock data.
- **FR-005**: The card MUST include altitude, ground speed, heading or direction, and distance-from-home values sourced from mock data.
- **FR-006**: The card MUST include a last-updated time field.
- **FR-007**: The card MUST include a visible data-source label with the value "mock data".
- **FR-008**: Sprint 1 implementation MUST NOT connect to ADS-B receiver hardware.
- **FR-009**: Sprint 1 implementation MUST NOT call live external APIs.
- **FR-010**: Sprint 1 implementation MUST keep display logic separated from future ADS-B hardware logic.
- **FR-011**: Sprint 1 implementation MUST place startup logic under `src/app/` and display logic under `src/display/`.
- **FR-012**: Documentation MUST explain how to run and verify the feature locally in mock mode.
- **FR-013**: Sprint 1 documentation MUST include Sprint 1 outcome notes in `docs/sprint-log.md`.
- **FR-014**: Feature verification MUST be provided through automated tests or clear manual verification steps.
- **FR-015**: Sprint 1 scope MUST exclude live ADS-B reception, USB receiver connection, nearest-aircraft calculation, configuration loading implementation, Raspberry Pi auto-start, LED behavior, maps, and external APIs.

### Key Entities *(include if feature involves data)*

- **AircraftCardData**: A single record of mock aircraft values used to render the Sprint 1 card, including callsign/flight number, optional aircraft type, altitude, speed, heading, distance from home, last updated time, and data source label.
- **DisplayCardField**: A presentational label-value element shown on the aircraft card.
- **MockDataSourceState**: A feature state indicating local mock data mode is active and no hardware or live API source is in use.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A new contributor can run the documented start command and see one aircraft card in under 5 minutes without connecting hardware.
- **SC-002**: 100% of required card fields are visible on screen from mock data during manual verification.
- **SC-003**: Feature validation succeeds with internet disabled and no connected ADS-B hardware.
- **SC-004**: Documentation enables a beginner to repeat the Sprint 1 verification steps without additional verbal instructions.
- **SC-005**: Source structure review confirms startup and display responsibilities are separated into their designated directories.

## Assumptions

- Sprint 0 repository baseline remains available and unchanged as the starting point for Sprint 1.
- Mock aircraft data can be static for this sprint and does not need real-time updates.
- A single-card display is sufficient for validating the first visible product slice.
- Manual verification is acceptable for Sprint 1 if clearly documented.
- Hardware integration work will be specified in later sprints and remains out of scope here.
