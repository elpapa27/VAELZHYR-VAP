
from registry import get_identity, validate_identifier


def verify_identity(identifier):
    """
    Checks whether a VAP identity exists in the registry.

    This function checks registration status only.
    It does not perform cryptographic authentication.
    """

    try:
        validate_identifier(identifier)
    except (ValueError, TypeError):
        return {
            "identifier": identifier,
            "exists": False,
            "verified": False,
            "status": "INVALID",
            "message": "Invalid VAP identifier."
        }

    identity = get_identity(identifier)

    if identity is None:
        return {
            "identifier": identifier,
            "exists": False,
            "verified": False,
            "status": "UNKNOWN",
            "message": "Identity not found in the registry."
        }

    return {
        "identifier": identity["identifier"],
        "exists": True,
        "verified": False,
        "entity_type": identity["entity_type"],
        "created_at": identity["created_at"],
        "status": identity["status"],
        "message": (
            "Identity found. Cryptographic verification "
            "has not been performed."
        )
    }


if __name__ == "__main__":
    print("VAELZHYR VAP Identity Verification")
    identifier = input("Enter VAP identifier: ")

    result = verify_identity(identifier)

    for key, value in result.items():
        print(f"{key}: {value}")
