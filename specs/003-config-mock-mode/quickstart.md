# Sprint 2 Quickstart

## Goal

Run SkyTrace with a local configuration file while keeping the existing mock aircraft card.

## Prerequisites

- Python 3.11 or newer
- No ADS-B hardware required
- No internet connection required

## Default Config File

Location:
- `config/default.json`

Expected settings in Sprint 2:
- `mode`
- `home_latitude`
- `home_longitude`
- `display_units`
- `refresh_interval_seconds`

## Run the App

```bash
python -m src.app.main
```

## Edit the Config

1. Open `config/default.json`.
2. Change one supported value.
3. Save the file.
4. Run `python -m src.app.main` again.
5. Confirm the app still starts and shows the mock aircraft card when `mode` is `mock`.

## Verify Invalid Config Handling

1. Open `config/default.json`.
2. Change one field to an unsupported or invalid value.
3. Run `python -m src.app.main`.
4. Confirm the app stops with a clear validation message.

## Verify Missing Config Handling

1. Temporarily move or rename `config/default.json`.
2. Run `python -m src.app.main`.
3. Confirm the app follows the documented missing-file behavior.
4. Restore the file after the check.

## Out of Scope Reminder

Sprint 2 does not add live ADS-B input, maps, hardware setup, or external APIs.
