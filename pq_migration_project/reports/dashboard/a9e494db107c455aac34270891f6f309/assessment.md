# Application cryptography assessment

Archive: WebGoat-main.zip
SHA-256: ab57ceb2afbe22b9daec1dfc2401254a5043f271671f4cfa7388f943a0599402

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 656 supported files (498 Java files). Found 23 source occurrences.

WebGoat identifies itself as deliberately insecure training software. Lesson/test findings must be reviewed separately from deployed application behavior.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | WebGoat-main/src/it/java/org/owasp/webgoat/integration/JWTLessonIntegrationTest.java:252 | test | KeyPairGenerator / RSA | public-key-review |
| F0002 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/challenges/challenge7/MD5.java:30 | lesson/example | Custom digest implementation / MD5 | classical-crypto-review |
| F0003 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:39 | lesson/example | KeyPairGenerator / RSA | public-key-review |
| F0004 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:67 | lesson/example | Signature / SHA256withRSA | public-key-review |
| F0005 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:96 | lesson/example | Signature / SHA256withRSA | public-key-review |
| F0006 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:144 | lesson/example | KeyFactory / RSA | public-key-review |
| F0007 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:39 | lesson/example | MessageDigest / MD5 | classical-crypto-review |
| F0008 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:84 | lesson/example | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0009 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/timing/TimingAttackSessionState.java:40 | lesson/example | Mac / HmacSHA256 | hash/mac/key-review |
| F0010 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/missingac/DisplayUser.java:33 | lesson/example | MessageDigest / SHA-256 | hash/mac/key-review |
| F0011 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/passwordstorage/PasswordStorageService.java:131 | lesson/example | MessageDigest / SHA-256 | hash/mac/key-review |
| F0012 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/passwordstorage/PasswordStorageService.java:141 | lesson/example | MessageDigest / SHA-256 | hash/mac/key-review |
| F0013 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/passwordstorage/PasswordStorageService.java:169 | lesson/example | Mac / HmacSHA256 | hash/mac/key-review |
| F0014 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/passwordstorage/PasswordStorageService.java:159 | lesson/example | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0015 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:48 | lesson/example | KeyPairGenerator / EC | public-key-review |
| F0016 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:165 | lesson/example | Signature / SHA256withECDSA | public-key-review |
| F0017 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:176 | lesson/example | MessageDigest / SHA-256 | hash/mac/key-review |
| F0018 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:290 | lesson/example | KeyFactory / EC | public-key-review |
| F0019 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:298 | lesson/example | KeyFactory / Ed25519 | public-key-review |
| F0020 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:303 | lesson/example | KeyFactory / RSA | public-key-review |
| F0021 | WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:316 | lesson/example | Signature / &lt;dynamic&gt; | unresolved |
| F0022 | WebGoat-main/src/main/resources/application-webgoat.properties:16 | application/config; deployment unverified | TLS configuration / TLS disabled/default false | tls-configuration-review |
| F0023 | WebGoat-main/src/test/java/org/owasp/webgoat/lessons/jwt/claimmisuse/JWTHeaderJKUEndpointTest.java:51 | test | KeyPairGenerator / RSA | public-key-review |

## How to use the output

1. Review each occurrence in the original source. Merge duplicates into actual assets and exclude lessons/tests from a production inventory as appropriate.
2. Complete `review_inventory.csv`: confirm algorithm and key size, protocol, role, exposure, data lifetime, effort, vendor support, criticality and dependencies. Blank fields are deliberately unknown, not zero.
3. Keep only reviewed public-key assets supported by the planner. Symmetric encryption, hashes, password KDFs and TLS configuration need separate review.
4. Save a completed inventory as a new CSV, then run `run_on_csv.py` on it. The worksheet is intentionally not runnable until completed.
5. Validate any migration with actual provider/protocol compatibility, key-management, performance, interoperability and rollback tests.

ML-KEM establishes keys; bulk data encryption remains a separate operation. ML-DSA/SLH-DSA address signatures. Encrypting the ZIP itself would not migrate the application.

## Limits

- Pattern-based Java/config triage; no dataflow or call-graph analysis.
- No application execution, dependency resolution, binary/keystore inspection or live TLS test.
- Dynamic algorithms, indirect calls, other languages and external services may be missed.
- Findings are source occurrences, not distinct deployed assets.
- Absence of a detected issue or presence of a PQC reference is not proof of security.
- Archive contents are input data, never instructions to execute.

Skipped files: 733; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0002: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0003: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0004: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0005: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0006: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0007: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0008: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0009: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0010: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0011: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0012: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0013: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0014: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0015: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0016: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0017: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0018: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0019: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0020: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0021: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0022: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0023: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
