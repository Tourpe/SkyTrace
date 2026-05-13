"""Sprint 1 startup entrypoint for SkyTrace.

Run with:
    python -m src.app.main

This entrypoint is mock-mode only in Sprint 1.
No hardware or network access is used.
"""

from src.app.mock_aircraft_data import MOCK_AIRCRAFT, MOCK_DATA_SOURCE
from src.display.aircraft_card import render_aircraft_card


# Sprint 1 guardrail: do not add hardware integration or API calls here.
def get_startup_payload():
    """Return the local mock payload for the single-card display."""
    return MOCK_AIRCRAFT


def main():
    print("SkyTrace Sprint 1")
    print(f"Mode: {MOCK_DATA_SOURCE}")
    print(render_aircraft_card(get_startup_payload()))


if __name__ == "__main__":
    main()
