
import unittest
import uuid
from datetime import datetime, timezone
from generator import generate_identifier


class TestVAPGenerator(unittest.TestCase):

    def test_protocol(self):
        result = generate_identifier()
        self.assertEqual(result["protocol"], "VAP")

    def test_identifier_format(self):
        result = generate_identifier()
        parts = result["identifier"].split(":")

        self.assertEqual(len(parts), 3)
        self.assertEqual(parts[0], "VAP")
        self.assertEqual(parts[1], "VAELZHYR")

        parsed_uuid = uuid.UUID(parts[2])
        self.assertEqual(str(parsed_uuid), parts[2])

    def test_unique_identifiers(self):
        identifiers = {
            generate_identifier()["identifier"]
            for _ in range(1000)
        }

        self.assertEqual(len(identifiers), 1000)

    def test_initial_status(self):
        result = generate_identifier()
        self.assertEqual(result["status"], "UNVERIFIED")

    def test_created_at_utc(self):
        result = generate_identifier()
        created_at = datetime.fromisoformat(result["created_at"])

        self.assertIsNotNone(created_at.tzinfo)
        self.assertEqual(created_at.utcoffset().total_seconds(), 0)


if __name__ == "__main__":
    unittest.main()

