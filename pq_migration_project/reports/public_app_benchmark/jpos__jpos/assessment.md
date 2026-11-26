# Application cryptography assessment

Archive: jpos/jpos@refs/heads/main.zip
SHA-256: 497a50bd9c363570b10941aac35a83461fee62e6875a2b311a3e5fc4b41f7359

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 1249 supported files (1172 Java files). Found 24 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | jPOS-main/jpos/src/main/java/org/jpos/iso/filter/MD5Filter.java:100 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0002 | jPOS-main/jpos/src/main/java/org/jpos/q2/Q2.java:1110 | application/config; deployment unverified | Cipher / DES | classical-crypto-review |
| F0003 | jPOS-main/jpos/src/main/java/org/jpos/q2/Q2.java:1380 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0004 | jPOS-main/jpos/src/main/java/org/jpos/q2/install/ModuleUtils.java:120 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0005 | jPOS-main/jpos/src/main/java/org/jpos/security/SensitiveString.java:80 | application/config; deployment unverified | KeyGenerator / AES | hash/mac/key-review |
| F0006 | jPOS-main/jpos/src/main/java/org/jpos/security/SensitiveString.java:87 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0007 | jPOS-main/jpos/src/main/java/org/jpos/security/SensitiveString.java:104 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0008 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCEHandler.java:77 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0009 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCEHandler.java:79 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0010 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCEHandler.java:281 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0011 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCEHandler.java:336 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0012 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCESecurityModule.java:133 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0013 | jPOS-main/jpos/src/main/java/org/jpos/security/jceadapter/JCESecurityModule.java:3255 | application/config; deployment unverified | MessageDigest / SHA | hash/mac/key-review |
| F0014 | jPOS-main/jpos/src/main/java/org/jpos/space/MD5Template.java:71 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0015 | jPOS-main/jpos/src/main/java/org/jpos/util/PGPHelper.java:245 | application/config; deployment unverified | Mac / HmacSHA256 | hash/mac/key-review |
| F0016 | jPOS-main/jpos/src/main/java/org/jpos/util/PGPHelper.java:648 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0017 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:2627 | test | KeyPairGenerator / RSA | public-key-review |
| F0018 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:2693 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0019 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:2929 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0020 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:3134 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0021 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:3297 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0022 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:3323 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0023 | jPOS-main/jpos/src/test/java/org/jpos/security/jceadapter/JCESecurityModuleTest.java:3486 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0024 | jPOS-main/jpos/src/test/java/org/jpos/securitytest/harness/DeterministicSeeds.java:33 | test | MessageDigest / SHA-256 | hash/mac/key-review |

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

Skipped files: 333; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
