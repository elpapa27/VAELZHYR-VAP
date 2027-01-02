VAELZHYR Identity Protocol (VAP)

Technical Specification

Specification Version: V0.3
Project: VAELZHYR
Protocol: VAP
Identifier Standard: UUID v4
Founder: Roberto Fuentes Cruz

1. Purpose

VAP is an open protocol designed to provide structured digital identities for people, animals, objects, organizations, artificial intelligence systems, and other digital entities.

Its purpose is to enable identity registration, interoperability, and cryptographic verification across compatible software systems.

2. Identifier Structure

Every VAP identity follows this canonical format:

VAP:VAELZHYR:<UUID>

Example:

VAP:VAELZHYR:550e8400-e29b-41d4-a716-446655440000

The identifier uses UUID version 4.

3. Entity Types

VAP supports the following entity categories:

* PERSON
* ANIMAL
* OBJECT
* ORGANIZATION
* AI_SYSTEM
* DIGITAL_ENTITY

Entity type information is stored separately from the identifier.

4. Identity Registry

The current prototype uses SQLite for identity registration and record management.

The registry supports:

* Identity registration.
* Identity retrieval.
* Duplicate identifier protection.
* Status management.
* Identity revocation.

5. Cryptographic Verification

The prototype uses Ed25519 digital signatures.

Its cryptographic functionality includes:

* Private and public key generation.
* Identity signing.
* Digital signature verification.
* Public-key-based verification.
* Identity activation following successful verification.

Private keys must remain under the control of their respective owners.

6. Identity Status

VAP defines three identity statuses:

UNVERIFIED

The identity is registered but has not completed verification.

ACTIVE

The identity has passed the prototype’s activation and verification process.

REVOKED

The identity has been revoked and must not be treated as active.

7. Verification Process

A compatible implementation is designed to:

1. Receive a VAP identifier.
2. Locate its registry record.
3. Retrieve the associated public key.
4. Verify the digital signature.
5. Check the identity status.
6. Return the verification result.

An identifier alone does not establish authenticity.

8. Security Principles

* Private keys must not be publicly exposed.
* Public keys are used for signature verification.
* Invalid signatures must not authorize activation.
* Revoked identities must not be reactivated through ordinary activation.
* Identity status must be checked during verification.

9. Testing and Validation

The current automated test suite contains 20 unit tests.

The suite covers identifier generation, registry operations, cryptographic functions, identity activation, verification, and revocation.

GitHub Actions is used for automated testing.

10. Development Roadmap

* V0.1: Founding document and initial prototype.
* V0.2: UUID-based identifier specification.
* V0.3: Registry implementation.
* V0.4: Cryptographic verification.
* V1.0: Stable public specification and interoperability release.

11. Official Principle

VAELZHYR: Identity. Interoperability. Verification.

Symbolic identity:

⟬ VØR-7HΛX-∞NØX ⟭

The symbolic identity represents the project and is not a cryptographic identifier.
