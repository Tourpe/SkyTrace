"""Load and validate local configuration for SkyTrace."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


DEFAULT_CONFIG_PATH = Path("config/default.json")
SUPPORTED_MODE = "mock"
SUPPORTED_DISPLAY_UNITS = "nautical"


class ConfigurationError(ValueError):
    """Raised when the local configuration file is missing or invalid."""


@dataclass(frozen=True)
class ApplicationConfig:
    mode: str
    home_latitude: float
    home_longitude: float
    display_units: str
    refresh_interval_seconds: float


def _require_field(data, field_name):
    if field_name not in data:
        raise ConfigurationError(
            f"Config error: missing required setting '{field_name}' in {DEFAULT_CONFIG_PATH}."
        )
    return data[field_name]


def _require_number(value, field_name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ConfigurationError(
            f"Config error: '{field_name}' must be a number in {DEFAULT_CONFIG_PATH}."
        )
    return float(value)


def load_application_config(config_path: Path | None = None) -> ApplicationConfig:
    path = config_path or DEFAULT_CONFIG_PATH

    try:
        raw_text = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ConfigurationError(
            f"Config error: {path} was not found. Add the file or restore the default Sprint 2 config."
        ) from exc

    try:
        raw_data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ConfigurationError(
            f"Config error: {path} is not valid JSON. Fix the file and try again."
        ) from exc

    if not isinstance(raw_data, dict):
        raise ConfigurationError(
            f"Config error: {path} must contain one JSON object with the required settings."
        )

    mode = _require_field(raw_data, "mode")
    if mode != SUPPORTED_MODE:
        raise ConfigurationError(
            f"Config error: 'mode' must be '{SUPPORTED_MODE}' in Sprint 2."
        )

    display_units = _require_field(raw_data, "display_units")
    if display_units != SUPPORTED_DISPLAY_UNITS:
        raise ConfigurationError(
            "Config error: 'display_units' must be 'nautical' in Sprint 2."
        )

    home_latitude = _require_number(
        _require_field(raw_data, "home_latitude"), "home_latitude"
    )
    if not -90 <= home_latitude <= 90:
        raise ConfigurationError(
            "Config error: 'home_latitude' must be between -90 and 90."
        )

    home_longitude = _require_number(
        _require_field(raw_data, "home_longitude"), "home_longitude"
    )
    if not -180 <= home_longitude <= 180:
        raise ConfigurationError(
            "Config error: 'home_longitude' must be between -180 and 180."
        )

    refresh_interval_seconds = _require_number(
        _require_field(raw_data, "refresh_interval_seconds"), "refresh_interval_seconds"
    )
    if refresh_interval_seconds <= 0:
        raise ConfigurationError(
            "Config error: 'refresh_interval_seconds' must be greater than 0."
        )

    return ApplicationConfig(
        mode=mode,
        home_latitude=home_latitude,
        home_longitude=home_longitude,
        display_units=display_units,
        refresh_interval_seconds=refresh_interval_seconds,
    )