import unittest
from datetime import datetime, timezone

import check_current_date as checker


class HumanReadableDatetimeTests(unittest.TestCase):
    def test_indonesian_output_includes_day_month_and_time(self):
        sample_dt = datetime(2023, 8, 17, 9, 30, 15)

        formatted = checker.human_readable_datetime(sample_dt, language="id")

        self.assertIn("Kamis", formatted)
        self.assertIn("17 Agustus 2023", formatted)
        self.assertTrue(formatted.endswith("pukul 09:30:15"))

    def test_english_output_without_time(self):
        sample_dt = datetime(2023, 12, 1, 21, 5)

        formatted = checker.human_readable_datetime(
            sample_dt, language="en", include_time=False
        )

        self.assertEqual("Friday, 1 December 2023", formatted)


class BuildOutputTests(unittest.TestCase):
    def test_build_output_includes_iso_timestamp(self):
        sample_dt = datetime(2023, 1, 2, 3, 4, tzinfo=timezone.utc)

        output = checker.build_output(sample_dt, language="en", include_time=False)

        self.assertIn("ISO: 2023-01-02T03:04:00+00:00", output)


class CurrentDatetimeTests(unittest.TestCase):
    def test_invalid_timezone_raises_value_error(self):
        if getattr(checker, "ZoneInfo", None) is None:
            self.skipTest("ZoneInfo is not available in this Python version")

        with self.assertRaises(ValueError):
            checker.current_datetime("Mars/OlympusMons")


if __name__ == "__main__":
    unittest.main()
