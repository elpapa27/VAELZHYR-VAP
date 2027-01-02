VAELZHYR-VAP

VAELZHYR Identity Protocol (VAP)

An open protocol designed for structured digital identity, interoperability, and cryptographic verification.

Mission

VAELZHYR aims to develop an open protocol that allows compatible software systems and artificial intelligence applications to identify, reference, register, and verify entities through structured digital identifiers.

Core Principles

* Identity
* Interoperability
* Verification
* Openness
* Universal applicability

Symbolic Identity

⟬ VØR-7HΛX-∞NØX ⟭

This symbolic identity represents the VAELZHYR project.

It is not a cryptographic identifier or proof of authenticity.

Technical Identifier

VAP identifiers follow this canonical structure:

VAP:VAELZHYR:<UUID>

Example:

VAP:VAELZHYR:550e8400-e29b-41d4-a716-446655440000

Identifier standard: UUID version 4.

Each identity receives a unique identifier designed to reduce the possibility of duplication.

Entity Types

VAP is designed to support identities representing:

* People
* Animals
* Objects
* Organizations
* Artificial intelligence systems
* Digital entities

Entity types are recorded separately from the identifier.

Verification System

The current prototype includes:

* Structured identity registration.
* SQLite-based identity registry.
* Ed25519 cryptographic key generation.
* Digital identity signing.
* Public-key signature verification.
* Identity activation.
* Identity status management.
* Revocation support.

A compatible implementation is designed to:

1. Read a VAP identifier.
2. Locate its registry record.
3. Obtain its public verification key.
4. Verify its digital signature.
5. Check its registration status.

An identifier alone does not prove authenticity.

Identity Status

VAP defines three identity statuses:

* UNVERIFIED
* ACTIVE
* REVOKED

Testing

The current automated test suite includes 20 passing unit tests covering:

* Identifier generation.
* UUID validation.
* Registry operations.
* Identity registration.
* Cryptographic signing.
* Signature verification.
* Identity activation.
* Identity revocation.

Continuous integration is configured through GitHub Actions.

Development Roadmap

* V0.1: Founding document and initial prototype.
* V0.2: UUID-based identifier specification.
* V0.3: Registry implementation.
* V0.4: Cryptographic verification.
* V1.0: Stable public specification and interoperability release.

Founder

Roberto Fuentes Cruz.

Official Principle

VAELZHYR: Identity. Interoperability. Verification.

⸻

Project: VAELZHYR

Protocol: VAP

Specification: V0.2

Identifier Standard: UUID v4
