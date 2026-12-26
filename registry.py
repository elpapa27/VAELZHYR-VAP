
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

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
                    ))
            )
        """)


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


def register_identity(identifier, entity_type):
    validate_identifier(identifier)

    if not isinstance(entity_type, str) or not entity_type.strip():
        raise ValueError("Entity type is required")

    created_at = datetime.now(timezone.utc).isoformat()

    with connect() as connection:
        connection.execute("""
            INSERT INTO identities
            (identifier, entity_type, created_at, status)
            VALUES (?, ?, ?, ?)
        """, (
            identifier,
            entity_type.strip(),
            created_at,
            "UNVERIFIED"
        ))

    return get_identity(identifier)


def get_identity(identifier):
    with connect() as connection:
        record = connection.execute("""
            SELECT * FROM identities
            WHERE identifier = ?
        """, (identifier,)).fetchone()

    return dict(record) if record else None


def update_status(identifier, new_status):
    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid identity status")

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

        if current_status != "UNVERIFIED":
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
