# Application cryptography assessment

Archive: openmrs/openmrs-core@a93b6293c906.zip
SHA-256: 52a30b2f07b396ac408bf7b3cfb81fa88368cf7f7195b125d6d4782ff7d77247

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 1773 supported files (1479 Java files). Found 7 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/main/java/org/openmrs/security/NoContextPasswordEncoderFactory.java:52 | application/config; deployment unverified | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0002 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/main/java/org/openmrs/util/Security.java:145 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0003 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/main/java/org/openmrs/util/Security.java:237 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0004 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/main/java/org/openmrs/util/Security.java:281 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0005 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/main/java/org/openmrs/util/Security.java:368 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0006 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/test/java/org/openmrs/security/OpenmrsDelegatingPasswordEncoderTest.java:227 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0007 | openmrs-core-a93b6293c9060256f0f4248830cc5f18fb56d8b1/api/src/test/java/org/openmrs/security/OpenmrsDelegatingPasswordEncoderTest.java:317 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |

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
