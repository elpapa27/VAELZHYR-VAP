
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DATABASE = Path(__file__).with_name("vap_registry.db")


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


def register_identity(identifier, entity_type):
    if not identifier.startswith("VAP:VAELZHYR:"):
        raise ValueError("Invalid VAP identifier")

    if not entity_type or not entity_type.strip():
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
    allowed_statuses = {
        "UNVERIFIED",
        "ACTIVE",
        "REVOKED"
    }

    if new_status not in allowed_statuses:
        raise ValueError("Invalid identity status")

    with connect() as connection:
        cursor = connection.execute("""
            UPDATE identities
            SET status = ?
            WHERE identifier = ?
        """, (new_status, identifier))

        return cursor.rowcount == 1


if __name__ == "__main__":
    initialize_registry()
    print("VAELZHYR VAP Registry initialized.")
