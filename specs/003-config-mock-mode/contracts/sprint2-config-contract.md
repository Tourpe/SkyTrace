# Sprint 2 Configuration Contract

## Config File Location

Default repository location:
- `config/default.json`

## Config File Shape

```json
{
  "mode": "mock",
  "home_latitude": 33.6407,
  "home_longitude": -84.4277,
  "display_units": "nautical",
  "refresh_interval_seconds": 5
}
```

## Field Requirements

- `mode`
  - Required string
  - Sprint 2 accepted value: `mock`
- `home_latitude`
  - Required number
  - Valid range: `-90` to `90`
- `home_longitude`
  - Required number
  - Valid range: `-180` to `180`
- `display_units`
  - Required string
  - Sprint 2 accepted value: `nautical`
- `refresh_interval_seconds`
  - Required positive number

## Startup Behavior Contract

1. The app reads `config/default.json` during startup.
2. If the file is valid and `mode` is `mock`, the app continues to render the existing mock aircraft card.
3. If the file is missing, the app follows the documented Sprint 2 missing-file behavior.
4. If the file is invalid, the app exits with a clear, beginner-friendly validation message.
5. Config parsing and validation remain in `src/config/`; display rendering remains outside the config layer.

## Non-Goals

This contract does not add support for:
- live ADS-B mode
- sample ADS-B parsing
- external APIs
- maps
- hardware setup
- UI-based settings changes
