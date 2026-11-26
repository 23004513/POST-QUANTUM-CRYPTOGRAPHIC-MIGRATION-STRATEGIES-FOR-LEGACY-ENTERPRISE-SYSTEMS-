# Application cryptography assessment

Archive: fineract-develop.zip
SHA-256: 52710df90e69f7332fe489c85935c3240e9f8d454fed693355b148f62d31b6e0

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 8019 supported files (7400 Java files). Found 7 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | fineract-develop/fineract-core/src/main/java/org/apache/fineract/commands/service/CommandSourceService.java:129 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0002 | fineract-develop/fineract-core/src/main/java/org/apache/fineract/infrastructure/security/utils/EncryptionUtil.java:42 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0003 | fineract-develop/fineract-core/src/main/java/org/apache/fineract/infrastructure/security/utils/EncryptionUtil.java:67 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0004 | fineract-develop/fineract-core/src/main/java/org/apache/fineract/infrastructure/security/utils/EncryptionUtil.java:92 | application/config; deployment unverified | SecretKeyFactory / PBKDF2WithHmacSHA1 | password-storage-review |
| F0005 | fineract-develop/fineract-core/src/test/java/org/apache/fineract/commands/service/CommandSourceServiceTest.java:220 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0006 | fineract-develop/fineract-provider/src/main/resources/application.properties:501 | application/config; deployment unverified | TLS configuration / TLS setting requires runtime resolution | tls-configuration-review |
| F0007 | fineract-develop/fineract-provider/src/test/resources/application-test.properties:290 | test | TLS configuration / TLS setting requires runtime resolution | tls-configuration-review |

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

Skipped files: 832; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0002: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0003: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0004: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0005: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0006: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0007: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
