# Give an application ZIP to the project

The project now has a local source-archive input step. No web upload or account is needed. The scanner reads the ZIP without extracting, building, running or modifying the application. It uses only Python's standard library. Instructions inside the submitted application are treated as input data, not commands.

## WebGoat: already scanned

Your archive is copied to `inputs/WebGoat-main.zip`. In VS Code, open `migration.code-workspace`, choose **Run and Debug > Scan application ZIP**, and run it. Or, in PowerShell at `C:\Users\admin\Downloads\pq_migration_project`:

```powershell
.\venv\Scripts\python.exe pq_migration_project\scan_application.py inputs\WebGoat-main.zip --output reports\webgoat
```

For another ZIP, copy it into `inputs` and change the archive filename and output directory. You can also pass an absolute path directly; copying is optional. Only scan applications you are authorized to inspect.

Outputs:

- `reports/webgoat/assessment.md`: readable assessment with source filenames and line numbers.
- `reports/webgoat/assessment.json`: source evidence, recommendations, coverage limits, skipped-file reasons and archive SHA-256.
- `reports/webgoat/review_inventory.csv`: incomplete public-key review worksheet for the planner. Blank fields mean unknown; they are not inferred costs or security measurements.

This scan found 23 source occurrences in 656 scanned files: 11 public-key references, 2 classical-crypto review items, 2 dynamically selected algorithms, 6 hash/MAC references, 1 password-KDF reference and 1 TLS configuration item. Contexts: 20 lesson/example, 2 test, 1 application/configuration. These are occurrences, not unique assets or confirmed vulnerabilities. The TLS setting defaults to false but can be overridden; effective runtime settings and upstream TLS termination are unknown.

## Meaning of the answer

**REVIEW_REQUIRED** means the source contains crypto/configuration evidence requiring review. It does not certify that the application is quantum-safe, prove that it is unsafe in deployment, or guarantee that a future migration is compatible. If no evidence is detected, the answer is **INSUFFICIENT_EVIDENCE**, not 'safe'.

An application is not normally made quantum-safe by encrypting its ZIP. Its key exchange, signatures, certificates, transport security and stored-data key management must be assessed separately. Post-quantum cryptography runs on ordinary computers; it does not require a quantum computer. NIST ML-KEM is for key establishment, and ML-DSA/SLH-DSA are for signatures. They are not direct substitutions for all cryptographic APIs. See [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) and [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final).

WebGoat is deliberately insecure teaching software. It is useful for testing scanner evidence collection, but removing its vulnerable lessons would change its teaching purpose. It cannot serve as proof that a production application is ready for PQ migration. [OWASP WebGoat](https://owasp.org/www-project-webgoat/)

## From scan to migration plan

The workflow is:

`application ZIP -> source evidence -> human-reviewed inventory -> simulation -> actual implementation and compatibility tests`

The scanner currently covers Java JCA calls and selected password/TLS configuration patterns. It does not resolve Java variables, inspect keystores or compiled dependencies, trace call graphs, discover deployed services, or measure crypto usage. Other languages require new scanner rules/parsers. It reports skipped files and coverage explicitly.

Before using the worksheet in the simulator:

1. Open the original source at the reported line. Decide which occurrences represent real deployed assets. Merge repeated calls for the same asset and exclude lessons/tests from a production inventory as appropriate.
2. Confirm algorithm and parameters. For example, observing `RSA` does not establish `RSA-2048`; observing `EC` does not establish whether it is ECDH or ECDSA or which curve it uses.
3. Fill the planner columns. `X` is data lifetime in years; `c` is estimated effort in person-weeks; `crit` is 1–5; `rt` is 0–1 sensitivity; `src`/`vendor` are booleans; `deps` is semicolon-separated IDs. `expo` is internet/partner/internal. `proto` is TLS/DBNET/CUSTOM/IPSEC; `kind` is transit/data/found. `type` and `alg` must be supported values from `sim.py`. Use `found` for signing infrastructure; do not invent dependency links or key sizes.
4. Retain only confirmed, supported public-key assets. Review hashes, password KDFs, symmetric encryption and TLS defaults separately. If a confirmed algorithm is unsupported, extend and validate the model rather than relabeling it as another algorithm.
5. Save a new file, for example `reports/webgoat/reviewed_inventory.csv`, then run:

```powershell
.\venv\Scripts\python.exe pq_migration_project\run_on_csv.py reports\webgoat\reviewed_inventory.csv 60 --json reports\webgoat\migration_plan.json
```

The number 60 is an example capacity in person-weeks/month; replace it with your actual team capacity. The original blank worksheet is intentionally rejected by the planner. No migration plan was generated from invented application costs or key sizes.

The planner output is an assumed schedule, not a transformed/encrypted application. To establish migration feasibility, implement and test the selected PQ protocols/providers, peer compatibility, key lifecycle, latency, failure behavior and rollback in an isolated test deployment.

## Validation

24 planner/scanner tests passed in the local project virtual environment, including archive traversal rejection, comment handling, multiline calls, dynamic-expression handling, report generation, context classification and the rule that a PQC reference is not certification. The actual WebGoat ZIP was scanned successfully. No WebGoat code was executed.
