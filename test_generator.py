
import unittest
from generator import generate_identifier

class TestVAPGenerator(unittest.TestCase):

    def test_identifier_format(self):
        result = generate_identifier()
        self.assertTrue(
            result["identifier"].startswith("VAP:VAELZHYR:")
        )

    def test_unique_identifiers(self):
        first = generate_identifier()
        second = generate_identifier()

        self.assertNotEqual(
            first["identifier"],
            second["identifier"]
        )

    def test_initial_status(self):
        result = generate_identifier()
        self.assertEqual(result["status"], "UNVERIFIED")

if __name__ == "__main__":
    unittest.main()
