
from registry import get_identity, validate_identifier
from crypto import verify_signature


def verify_identity(identifier):
    """
    Verify a VAP identity using its stored Ed25519 signature.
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

    public_key = identity.get("public_key")
    signature = identity.get("signature")

    signature_valid = False

    if public_key is not None and signature is not None:
        signature_valid = verify_signature(
            identifier,
            signature,
            public_key
        )

    verified = (
        identity["status"] == "ACTIVE"
        and signature_valid
    )

    if verified:
        message = "Identity successfully verified."
    elif identity["status"] == "REVOKED":
        message = "Identity has been revoked."
    elif not signature_valid:
        message = "Cryptographic signature is missing or invalid."
    else:
        message = "Identity signature is valid but identity is not active."

    return {
        "identifier": identity["identifier"],
        "exists": True,
        "verified": verified,
        "entity_type": identity["entity_type"],
        "created_at": identity["created_at"],
        "status": identity["status"],
        "message": message
    }


if __name__ == "__main__":
    print("VAELZHYR VAP Identity Verification")

    identifier = input("Enter VAP identifier: ")
    result = verify_identity(identifier)

    for key, value in result.items():
        print(f"{key}: {value}")
