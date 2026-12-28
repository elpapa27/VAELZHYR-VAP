
import unittest
import tempfile
import uuid
from pathlib import Path
from unittest.mock import patch

import registry
from crypto import generate_key_pair, sign_identity


class TestVAPRegistry(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "test_registry.db"

        self.patcher = patch.object(
            registry, "DATABASE", self.database
        )
        self.patcher.start()

        registry.initialize_registry()

        self.identifier = f"VAP:VAELZHYR:{uuid.uuid4()}"

    def tearDown(self):
        self.patcher.stop()
        self.temp_dir.cleanup()

    def test_registry_initialization(self):
        self.assertTrue(self.database.exists())

    def test_register_identity(self):
        result = registry.register_identity(
            self.identifier, "AI_SYSTEM"
        )

        self.assertEqual(result["identifier"], self.identifier)
        self.assertEqual(result["entity_type"], "AI_SYSTEM")
        self.assertEqual(result["status"], "UNVERIFIED")

    def test_get_identity(self):
        registry.register_identity(self.identifier, "AI_SYSTEM")
        result = registry.get_identity(self.identifier)

        self.assertIsNotNone(result)
        self.assertEqual(result["identifier"], self.identifier)

    def test_unknown_identity(self):
        self.assertIsNone(registry.get_identity("UNKNOWN"))

    def test_duplicate_identifier(self):
        registry.register_identity(self.identifier, "AI_SYSTEM")

        with self.assertRaises(Exception):
            registry.register_identity(
                self.identifier, "ORGANIZATION"
            )

    def test_update_status(self):
        private_key, public_key = generate_key_pair()
        signature = sign_identity(self.identifier, private_key)

        registry.register_identity(
            self.identifier,
            "AI_SYSTEM",
            public_key,
            signature
        )

        result = registry.activate_identity(self.identifier)

        self.assertTrue(result)
        self.assertEqual(
            registry.get_identity(self.identifier)["status"],
            "ACTIVE"
        )

    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            registry.update_status(
                self.identifier, "INVALID"
            )

    def test_invalid_uuid(self):
        with self.assertRaises(ValueError):
            registry.register_identity(
                "VAP:VAELZHYR:NOT-A-UUID",
                "AI_SYSTEM"
            )

    def test_wrong_protocol(self):
        with self.assertRaises(ValueError):
            registry.register_identity(
                f"OTHER:VAELZHYR:{uuid.uuid4()}",
                "AI_SYSTEM"
            )

    def test_revoked_identity_cannot_be_activated(self):
        registry.register_identity(self.identifier, "AI_SYSTEM")
        registry.update_status(self.identifier, "REVOKED")

        result = registry.update_status(
            self.identifier, "ACTIVE"
        )

        self.assertFalse(result)
        self.assertEqual(
            registry.get_identity(self.identifier)["status"],
            "REVOKED"
        )


if __name__ == "__main__":
    unittest.main()
