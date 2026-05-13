"""Sprint 2 startup entrypoint for SkyTrace.

Run with:
    python -m src.app.main

This entrypoint reads local configuration in Sprint 2.
No hardware or network access is used.
"""

from src.app.mock_aircraft_data import MOCK_AIRCRAFT, MOCK_DATA_SOURCE
from src.config.loader import ConfigurationError, load_application_config
from src.display.aircraft_card import render_aircraft_card


# Sprint 2 guardrail: do not add hardware integration or API calls here.
def get_startup_payload(config):
    """Return the local mock payload for the single-card display."""
    if config.mode != "mock":
        raise ConfigurationError("Config error: only 'mock' mode is supported in Sprint 2.")
    return MOCK_AIRCRAFT


def main():
    try:
        config = load_application_config()
    except ConfigurationError as exc:
        raise SystemExit(str(exc)) from exc

    print("SkyTrace Sprint 2")
    print(f"Mode: {config.mode}")
    print(render_aircraft_card(get_startup_payload(config)))


if __name__ == "__main__":
    main()
