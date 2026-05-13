import unittest

from src.app.main import get_startup_payload
from src.display.aircraft_card import render_aircraft_card


class TestMockAircraftCard(unittest.TestCase):
    def test_renders_single_card_fields(self):
        payload = get_startup_payload()
        card = render_aircraft_card(payload)

        self.assertIn("Callsign:", card)
        self.assertIn("Altitude:", card)
        self.assertIn("Ground Speed:", card)
        self.assertIn("Heading:", card)
        self.assertIn("Distance:", card)
        self.assertIn("Last Updated:", card)
        self.assertIn("Source:", card)

    def test_data_source_is_mock_data(self):
        payload = get_startup_payload()
        self.assertEqual(payload["data_source"], "mock data")

    def test_startup_payload_is_local_mock_shape(self):
        payload = get_startup_payload()
        required = {
            "callsign",
            "altitude_ft",
            "ground_speed_kt",
            "heading_deg",
            "distance_home_nm",
            "last_updated",
            "data_source",
        }
        self.assertTrue(required.issubset(payload.keys()))


if __name__ == "__main__":
    unittest.main()
