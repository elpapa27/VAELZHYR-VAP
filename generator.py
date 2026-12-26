
import uuid
from datetime import datetime, timezone

PROTOCOL = "VAP"
PROJECT = "VAELZHYR"

def generate_identifier():
    unique_id = uuid.uuid4()

    identifier = f"{PROTOCOL}:{PROJECT}:{unique_id}"

    return {
        "protocol": PROTOCOL,
        "identifier": identifier,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "UNVERIFIED"
    }

if __name__ == "__main__":
    result = generate_identifier()

    for key, value in result.items():
        print(f"{key}: {value}")

