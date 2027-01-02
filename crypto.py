from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
Ed25519PrivateKey,
Ed25519PublicKey,
)
from cryptography.hazmat.primitives import serialization

def generate_key_pair(password=None):
“”“Generate an Ed25519 private/public key pair.”””

if password is not None:
    if not isinstance(password, bytes) or not password:
        raise ValueError("Password must be non-empty bytes")
    encryption = serialization.BestAvailableEncryption(password)
else:
    encryption = serialization.NoEncryption()
private_key = Ed25519PrivateKey.generate()
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=encryption,
)
public_pem = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)
return private_pem, public_pem

def sign_identity(identifier, private_pem, password=None):
“”“Sign a VAELZHYR identity identifier.”””

if not isinstance(identifier, str) or not identifier:
    raise ValueError("Invalid identity identifier")
if not isinstance(private_pem, bytes):
    raise TypeError("Private key must be bytes")
if password is not None and not isinstance(password, bytes):
    raise TypeError("Password must be bytes")
private_key = serialization.load_pem_private_key(
    private_pem,
    password=password,
)
if not isinstance(private_key, Ed25519PrivateKey):
    raise ValueError("Key must be an Ed25519 private key")
return private_key.sign(identifier.encode("utf-8"))

def verify_signature(identifier, signature, public_pem):
“”“Verify an Ed25519 identity signature.”””

if not isinstance(identifier, str) or not identifier:
    return False
if not isinstance(signature, bytes):
    return False
if not isinstance(public_pem, bytes):
    return False
try:
    public_key = serialization.load_pem_public_key(public_pem)
    if not isinstance(public_key, Ed25519PublicKey):
        return False
    public_key.verify(
        signature,
        identifier.encode("utf-8"),
    )
    return True
except (InvalidSignature, ValueError, TypeError):
    return False
