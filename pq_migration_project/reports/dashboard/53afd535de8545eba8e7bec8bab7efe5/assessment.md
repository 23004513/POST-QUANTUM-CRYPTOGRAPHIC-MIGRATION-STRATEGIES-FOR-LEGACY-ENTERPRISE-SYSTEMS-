# Application cryptography assessment

Archive: openmrs-core-master.zip
SHA-256: f22fc52b57c3cb99f93152ed7e5d069b793cde7011542a0cf2e773d8d92b4f8c

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 1773 supported files (1479 Java files). Found 7 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | openmrs-core-master/api/src/main/java/org/openmrs/security/NoContextPasswordEncoderFactory.java:52 | application/config; deployment unverified | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0002 | openmrs-core-master/api/src/main/java/org/openmrs/util/Security.java:145 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0003 | openmrs-core-master/api/src/main/java/org/openmrs/util/Security.java:237 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0004 | openmrs-core-master/api/src/main/java/org/openmrs/util/Security.java:281 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0005 | openmrs-core-master/api/src/main/java/org/openmrs/util/Security.java:368 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0006 | openmrs-core-master/api/src/test/java/org/openmrs/security/OpenmrsDelegatingPasswordEncoderTest.java:227 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0007 | openmrs-core-master/api/src/test/java/org/openmrs/security/OpenmrsDelegatingPasswordEncoderTest.java:317 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |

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

Skipped files: 249; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0002: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0003: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0004: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0005: **More evidence needed**. Resolve runtime algorithm or deployment configuration. Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.
- F0006: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0007: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
