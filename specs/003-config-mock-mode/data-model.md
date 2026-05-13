# Sprint 2 Data Model

## ApplicationConfig

Purpose:
- Represents the startup configuration loaded from the local config file.

Fields:
- `mode`: string
  - Required
  - Sprint 2 valid value: `mock`
- `home_latitude`: number
  - Required
  - Must be between `-90` and `90`
- `home_longitude`: number
  - Required
  - Must be between `-180` and `180`
- `display_units`: string
  - Required
  - Sprint 2 valid values: `nautical`
- `refresh_interval_seconds`: integer or number
  - Required
  - Must be greater than `0`

Validation rules:
- All five fields must be present.
- Unsupported enum-like values must produce a clear validation error.
- Numeric fields must be numeric and in range.
- Missing file handling and invalid file handling must be distinguishable at startup.

## ConfigValidationResult

Purpose:
- Captures the outcome of loading and validating configuration before the app renders the card.

States:
- `valid`: configuration is complete and usable.
- `missing`: configuration file was not found and startup must follow the documented missing-file behavior.
- `invalid`: configuration exists but has missing, malformed, or out-of-range values.

Outputs:
- Either a valid `ApplicationConfig` or a beginner-friendly error message.

## MockModeState

Purpose:
- Represents the runtime condition where startup has accepted configuration and the app should continue using the existing mock aircraft payload.

Rules:
- Enabled when `ApplicationConfig.mode == "mock"`.
- Must preserve existing card rendering and `mock data` source labeling.
- Must not introduce live ADS-B, API, or hardware behavior in Sprint 2.
