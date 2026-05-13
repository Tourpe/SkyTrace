# Data Model: Sprint 1 Static Aircraft Card Using Mock Data

Sprint 1 introduces a minimal display-oriented data model for one aircraft card.

## Entity: AircraftCardData
- Purpose: Represents the single aircraft record rendered on screen in mock mode.
- Fields:
  - `callsign` (string, required): Flight number or callsign shown prominently.
  - `aircraft_type` (string, optional): Aircraft model/type when available.
  - `altitude_ft` (number, required): Altitude value in feet.
  - `ground_speed_kt` (number, required): Ground speed in knots.
  - `heading_deg` (number or string, required): Direction/heading value.
  - `distance_home_nm` (number, required): Mock distance from home in nautical miles.
  - `last_updated` (string, required): Display-safe timestamp text.
  - `data_source` (string, required): Must be `mock data` in Sprint 1.
- Validation Rules:
  - `callsign` must be non-empty.
  - Numeric values should be non-negative.
  - `data_source` must equal `mock data`.

## Entity: CardDisplayState
- Purpose: Describes what the UI should render for the single-card screen.
- Fields:
  - `mode` (enum, required): `mock` for Sprint 1.
  - `card` (AircraftCardData, required): Single card payload.
  - `rendered` (boolean, required): Whether card output is visible.
- Validation Rules:
  - `mode` must be `mock` in Sprint 1.
  - `rendered` is true only after successful startup and display render.

## Entity: ManualVerificationStep
- Purpose: A repeatable check used to confirm Sprint 1 acceptance.
- Fields:
  - `id` (string, required): Stable step identifier.
  - `action` (string, required): User action to perform.
  - `expected_result` (string, required): Pass condition.
  - `requires_hardware` (boolean, required): Must remain `false`.
- Validation Rules:
  - Each acceptance criterion must map to one or more verification steps.
  - No step may require internet access or connected ADS-B hardware.

## Relationships
- `CardDisplayState.card` references exactly one `AircraftCardData` instance.
- `ManualVerificationStep` validates both `CardDisplayState` visibility and `AircraftCardData` field completeness.
