# Application cryptography assessment

Archive: LegacyInventoryTest2.zip
SHA-256: da59117daf78334eb493923592785fdde77c1b027b0cb906727dc5de8fe64d31

Verdict: **INSUFFICIENT_EVIDENCE**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 1 supported files (0 Java files). Found 0 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|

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

Skipped files: 2; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

# Application-specific migration roadmap

Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.

Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.

No public-key or unresolved algorithm findings were detected; this is not evidence of migration readiness.

## Replacement decisions

Application modified/encrypted: **No — assessment only**.

