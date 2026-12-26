VAELZHYR Identity Protocol (VAP)

Technical Specification V0.2

1. Purpose

VAELZHYR Identity Protocol (VAP) is an open protocol designed to provide structured identification and verification of digital entities across compatible systems.

Its objective is to establish a consistent identity format that software, services, and compatible AI systems can read and interpret.

2. Canonical Identifier Format

Every VAP identifier must follow this structure:

VAP:VAELZHYR:<UUID>

Example:

VAP:VAELZHYR:550e8400-e29b-41d4-a716-446655440000

The identifier consists of three components:

* VAP: Protocol designation.
* VAELZHYR: Project namespace.
* UUID: Unique identifier generated using UUID version 4.

UUIDs must use the canonical hexadecimal representation with hyphens and lowercase letters.

3. Uniqueness

Each VAP identity must receive its own UUID.

UUID version 4 is used to make accidental identifier collisions extremely unlikely.

An identifier must never be intentionally reassigned to a different entity.

4. Entity Types

A VAP identity may represent different types of digital entities, including:

* Software applications.
* Artificial intelligence systems.
* Digital agents.
* Organizations.
* Other registered digital entities.

The entity type must be recorded separately from the identifier.

5. Registry

The VAP registry is intended to maintain records containing:

* VAP identifier.
* Entity type.
* Creation timestamp.
* Public verification key.
* Registration status.
* Protocol version.

A registry implementation must provide a way to retrieve and inspect identity records.

Implementation status: Registry functionality is planned and has not yet been implemented.

6. Authentication and Verification

An identifier alone does not prove authenticity or ownership.

Authenticity verification must rely on cryptographic signatures and an associated trusted public key.

The protocol is designed to support Ed25519 digital signatures.

A compatible verifier should be able to:

1. Retrieve the identity record.
2. Obtain its public verification key.
3. Verify the digital signature.
4. Report the verification result.

Implementation status: Cryptographic verification is planned and has not yet been implemented.

7. Identity Status

VAP defines the following identity statuses:

* UNVERIFIED: Identity has been generated but has not completed verification.
* ACTIVE: Identity has been registered and recognized as active.
* REVOKED: Identity has been revoked and must no longer be considered active.

A status must not be treated as proof of authenticity without a trusted registry and verification process.

8. AI Compatibility

VAP is designed to allow compatible AI systems to:

* Read VAP identifiers.
* Interpret identity records.
* Recognize entity types.
* Check registration status.
* Verify digital signatures when supported.

AI compatibility requires explicit implementation by each participating system.

An AI system must not claim an identity is verified merely because it can read its identifier.

9. Openness and Interoperability

VAP is intended as an open protocol.

Developers may implement compatible software, registries, and verification tools.

Implementations should follow this specification to maintain interoperability.

10. Security Principles

VAP implementations should follow these principles:

* Unique identifiers.
* Cryptographic verification.
* Public-key-based authentication.
* Clear identity status.
* No assumption of trust based on an identifier alone.
* Transparent verification results.

11. Versioning

Current specification: VAP 0.2

Protocol name: VAELZHYR Identity Protocol

Short designation: VAP

Identifier namespace: VAELZHYR

Identifier standard: UUID v4

12. Project Identity

Project: VAELZHYR

Protocol: VAELZHYR Identity Protocol (VAP)

Founder: Roberto Fuentes Cruz

Core principles:

Identity. Interoperability. Verification.

VAELZHYR Identity.
