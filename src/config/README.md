# Config Layer

Purpose:
- Holds configuration loading and validation logic for SkyTrace.
- Keeps startup settings separate from app orchestration and display rendering.

Sprint 2 status:
- `config/default.json` is the beginner-editable config file used at startup.
- `src/config/loader.py` loads and validates the required Sprint 2 settings.
- Only `mock` mode is supported in Sprint 2.

Sprint 2 settings:
- `mode`: must be `mock`
- `home_latitude`: number between `-90` and `90`
- `home_longitude`: number between `-180` and `180`
- `display_units`: must be `nautical`
- `refresh_interval_seconds`: number greater than `0`
