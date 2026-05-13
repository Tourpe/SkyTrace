# Contract: Sprint 1 Mock Aircraft Card

## Purpose

Define the minimum required behavior and artifacts for the Sprint 1 static aircraft card feature.

## Runtime Contract

1. The feature must start locally without hardware.
2. The feature must render exactly one aircraft card.
3. The card must visibly include:
   - callsign/flight number
   - aircraft type if available
   - altitude
   - ground speed
   - heading/direction
   - distance from home (mock value)
   - last updated time
   - data source label `mock data`

## Data Source Contract

1. Data source must be local mock data.
2. No ADS-B receiver integration in Sprint 1.
3. No external API calls in Sprint 1.
4. No internet dependency in Sprint 1.

## Structure Contract

1. Startup logic resides under `src/app/`.
2. Display logic resides under `src/display/`.
3. Hardware-specific logic must not be introduced into this sprint implementation.

## Documentation Contract

1. `README.md` must document run command and manual verification.
2. `docs/sprint-log.md` must include Sprint 1 outcome entry.
3. Verification instructions must clearly indicate mock mode.

## Out-of-Scope Contract

Sprint 1 must not include:
- live ADS-B reception
- USB receiver connection logic
- nearest-aircraft calculation
- configuration loading implementation
- Raspberry Pi auto-start behavior
- maps
- external APIs
- LED strip/ring behavior
