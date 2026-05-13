"""Render a single readable aircraft card.

Sprint 1 scope:
- One card only
- Local mock data only
- No ADS-B hardware or live API integration
"""


def _format_altitude(value):
    return f"{value} ft"


def _format_speed(value):
    return f"{value} kt"


def _format_heading(value):
    return f"{value} deg"


def _format_distance(value):
    return f"{value} nm"


def _format_optional_type(value):
    return value if value else "N/A"


def render_aircraft_card(data):
    """Return one printable aircraft card as a multi-line string."""
    lines = [
        "================ AIRCRAFT CARD ================",
        f"Callsign:     {data['callsign']}",
        f"Type:         {_format_optional_type(data.get('aircraft_type'))}",
        f"Altitude:     {_format_altitude(data['altitude_ft'])}",
        f"Ground Speed: {_format_speed(data['ground_speed_kt'])}",
        f"Heading:      {_format_heading(data['heading_deg'])}",
        f"Distance:     {_format_distance(data['distance_home_nm'])}",
        f"Last Updated: {data['last_updated']}",
        f"Source:       {data['data_source']}",
        "===============================================",
    ]
    return "\n".join(lines)
