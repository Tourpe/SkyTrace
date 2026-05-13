import json
import tempfile
import unittest
from pathlib import Path

from src.config.loader import ConfigurationError, load_application_config


def write_config_file(contents):
    temp_dir = tempfile.TemporaryDirectory()
    config_path = Path(temp_dir.name) / "default.json"
    config_path.write_text(json.dumps(contents), encoding="utf-8")
    return temp_dir, config_path


class TestConfigLoader(unittest.TestCase):
    def test_loads_valid_config(self):
        temp_dir, config_path = write_config_file(
            {
                "mode": "mock",
                "home_latitude": 33.6407,
                "home_longitude": -84.4277,
                "display_units": "nautical",
                "refresh_interval_seconds": 5,
            }
        )
        self.addCleanup(temp_dir.cleanup)

        config = load_application_config(config_path)

        self.assertEqual(config.mode, "mock")
        self.assertEqual(config.display_units, "nautical")
        self.assertEqual(config.home_latitude, 33.6407)
        self.assertEqual(config.home_longitude, -84.4277)
        self.assertEqual(config.refresh_interval_seconds, 5)

    def test_raises_clear_error_when_config_is_missing(self):
        missing_path = Path(tempfile.gettempdir()) / "skytrace-missing-config.json"

        with self.assertRaises(ConfigurationError) as context:
            load_application_config(missing_path)

        self.assertIn("was not found", str(context.exception))

    def test_rejects_invalid_mode(self):
        temp_dir, config_path = write_config_file(
            {
                "mode": "live",
                "home_latitude": 33.6407,
                "home_longitude": -84.4277,
                "display_units": "nautical",
                "refresh_interval_seconds": 5,
            }
        )
        self.addCleanup(temp_dir.cleanup)

        with self.assertRaises(ConfigurationError) as context:
            load_application_config(config_path)

        self.assertIn("'mode' must be 'mock'", str(context.exception))

    def test_rejects_invalid_display_units(self):
        temp_dir, config_path = write_config_file(
            {
                "mode": "mock",
                "home_latitude": 33.6407,
                "home_longitude": -84.4277,
                "display_units": "metric",
                "refresh_interval_seconds": 5,
            }
        )
        self.addCleanup(temp_dir.cleanup)

        with self.assertRaises(ConfigurationError) as context:
            load_application_config(config_path)

        self.assertIn("'display_units' must be 'nautical'", str(context.exception))

    def test_rejects_out_of_range_coordinates(self):
        temp_dir, config_path = write_config_file(
            {
                "mode": "mock",
                "home_latitude": 120,
                "home_longitude": -84.4277,
                "display_units": "nautical",
                "refresh_interval_seconds": 5,
            }
        )
        self.addCleanup(temp_dir.cleanup)

        with self.assertRaises(ConfigurationError) as context:
            load_application_config(config_path)

        self.assertIn("'home_latitude' must be between -90 and 90", str(context.exception))

    def test_rejects_non_positive_refresh_interval(self):
        temp_dir, config_path = write_config_file(
            {
                "mode": "mock",
                "home_latitude": 33.6407,
                "home_longitude": -84.4277,
                "display_units": "nautical",
                "refresh_interval_seconds": 0,
            }
        )
        self.addCleanup(temp_dir.cleanup)

        with self.assertRaises(ConfigurationError) as context:
            load_application_config(config_path)

        self.assertIn("'refresh_interval_seconds' must be greater than 0", str(context.exception))


if __name__ == "__main__":
    unittest.main()