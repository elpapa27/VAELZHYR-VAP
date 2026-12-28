
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

from crypto.crypto import verify_signature

DATABASE = Path(__file__).with_name("vap_registry.db")

PROTOCOL = "VAP"
PROJECT = "VAELZHYR"

VALID_STATUSES = {
    "UNVERIFIED",
    "ACTIVE",
    "REVOKED"
}


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_registry():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS identities (
                identifier TEXT PRIMARY KEY,
                entity_type TEXT NOT NULL,
                created_at TEXT NOT NULL,
                status TEXT NOT NULL
                    CHECK (status IN (
                        'UNVERIFIED',
                        'ACTIVE',
                        'REVOKED'
                    )),
                public_key BLOB,
                signature BLOB
            )
        """)

        columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(identities)"
            )
        }

        if "public_key" not in columns:
            connection.execute(
                "ALTER TABLE identities ADD COLUMN public_key BLOB"
            )

        if "signature" not in columns:
            connection.execute(
                "ALTER TABLE identities ADD COLUMN signature BLOB"
            )


def validate_identifier(identifier):
    if not isinstance(identifier, str):
        raise ValueError("Identifier must be a string")

    parts = identifier.split(":")

    if len(parts) != 3:
        raise ValueError("Invalid VAP identifier format")

    if parts[0] != PROTOCOL or parts[1] != PROJECT:
        raise ValueError("Invalid VAP protocol or namespace")

    try:
        parsed_uuid = uuid.UUID(parts[2])
    except ValueError:
        raise ValueError("Invalid UUID")

    if parsed_uuid.version != 4:
        raise ValueError("Identifier must use UUID version 4")

    if str(parsed_uuid) != parts[2]:
        raise ValueError("UUID must use canonical lowercase format")


def register_identity(
    identifier,
    entity_type,
    public_key=None,
    signature=None
):
    validate_identifier(identifier)

    if not isinstance(entity_type, str) or not entity_type.strip():
        raise ValueError("Entity type is required")

    if (public_key is None) != (signature is None):
        raise ValueError("Public key and signature must be provided together")

    if public_key is not None:
        if not isinstance(public_key, bytes):
            raise ValueError("Public key must be bytes")

        if not isinstance(signature, bytes):
            raise ValueError("Signature must be bytes")

        if not verify_signature(identifier, signature, public_key):
            raise ValueError("Invalid identity signature")

    created_at = datetime.now(timezone.utc).isoformat()

    with connect() as connection:
        connection.execute("""
            INSERT INTO identities
            (identifier, entity_type, created_at, status,
             public_key, signature)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            identifier,
            entity_type.strip(),
            created_at,
            "UNVERIFIED",
            public_key,
            signature
        ))

    return get_identity(identifier)


def get_identity(identifier):
    with connect() as connection:
        record = connection.execute("""
            SELECT * FROM identities
            WHERE identifier = ?
        """, (identifier,)).fetchone()

    return dict(record) if record else None


def activate_identity(identifier):
    identity = get_identity(identifier)

    if identity is None:
        return False

    if identity["status"] != "UNVERIFIED":
        return False

    public_key = identity["public_key"]
    signature = identity["signature"]

    if not public_key or not signature:
        return False

    if not verify_signature(identifier, signature, public_key):
        return False

    with connect() as connection:
        cursor = connection.execute("""
            UPDATE identities
            SET status = 'ACTIVE'
            WHERE identifier = ?
            AND status = 'UNVERIFIED'
        """, (identifier,))

        return cursor.rowcount == 1


def update_status(identifier, new_status):
    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid identity status")

    # Activation must use cryptographic verification.
    if new_status == "ACTIVE":
        return False

    with connect() as connection:
        record = connection.execute("""
            SELECT status FROM identities
            WHERE identifier = ?
        """, (identifier,)).fetchone()

        if record is None:
            return False

        current_status = record["status"]

        if current_status == "REVOKED":
            return False

        if current_status == new_status:
            return True

        if new_status != "REVOKED":
            return False

        connection.execute("""
            UPDATE identities
            SET status = ?
            WHERE identifier = ?
        """, (new_status, identifier))

    return True


if __name__ == "__main__":
    initialize_registry()
    print("VAELZHYR VAP Registry initialized.")
