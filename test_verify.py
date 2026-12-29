import unittest
import tempfile
import uuid
from pathlib import Path
from unittest.mock import patch

import registry
from verify import verify_identity
from crypto import generate_key_pair, sign_identity


class TestVAPVerification(unittest.TestCase):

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

    def test_existing_identity(self):
        registry.register_identity(self.identifier, "AI_SYSTEM")

        result = verify_identity(self.identifier)

        self.assertTrue(result["exists"])
        self.assertFalse(result["verified"])
        self.assertEqual(result["status"], "UNVERIFIED")
        self.assertEqual(result["entity_type"], "AI_SYSTEM")

    def test_unknown_identity(self):
        result = verify_identity(
            f"VAP:VAELZHYR:{uuid.uuid4()}"
        )

        self.assertFalse(result["exists"])
        self.assertEqual(result["status"], "UNKNOWN")

    def test_invalid_identifier(self):
        result = verify_identity("INVALID-ID")

        self.assertFalse(result["exists"])
        self.assertEqual(result["status"], "INVALID")

    def test_revoked_identity(self):
        registry.register_identity(self.identifier, "AI_SYSTEM")
        registry.update_status(self.identifier, "REVOKED")

        result = verify_identity(self.identifier)

        self.assertTrue(result["exists"])
        self.assertEqual(result["status"], "REVOKED")
        self.assertFalse(result["verified"])

    def test_active_identity(self):
        private_key, public_key = generate_key_pair()
        signature = sign_identity(self.identifier, private_key)

        registry.register_identity(
            self.identifier,
            "AI_SYSTEM",
            public_key,
            signature
        )

        activation_result = registry.activate_identity(self.identifier)

        self.assertTrue(
            activation_result,
            "Identity activation failed: cryptographic verification rejected the signature."
        )

        result = verify_identity(self.identifier)

        self.assertTrue(result["exists"])
        self.assertEqual(result["status"], "ACTIVE")
        self.assertTrue(result["verified"])


if __name__ == "__main__":
    unittest.main()
