"""Static mock aircraft data for Sprint 1.

This module is intentionally local and offline-only.
Do not add network calls or hardware access in Sprint 1.
"""

MOCK_DATA_SOURCE = "mock data"

MOCK_AIRCRAFT = {
    "callsign": "SKY123",
    "aircraft_type": "C172",
    "altitude_ft": 4500,
    "ground_speed_kt": 118,
    "heading_deg": 72,
    "distance_home_nm": 12.4,
    "last_updated": "2026-05-12 14:20:00",
    "data_source": MOCK_DATA_SOURCE,
}
