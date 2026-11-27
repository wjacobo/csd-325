# Name: Walter Jacobo
# Date: November 2026
# Assignment: CSD325 Module 7.2 - Test Cases
# Purpose: Test the city_country function using unittest.

import unittest
from city_functions import city_country


class CitiesTestCase(unittest.TestCase):
    """Tests for the city_country function."""

    def test_city_country(self):
        """Check that city and country are formatted correctly."""
        formatted_location = city_country("santiago", "chile")
        self.assertEqual(formatted_location, "Santiago, Chile")


if __name__ == "__main__":
    unittest.main()
