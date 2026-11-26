# Post-quantum migration project: review and running guide


## What this project does, in everyday words

This project is a learning and planning tool. It does **not** make an uploaded application quantum-safe. There are two separate demonstrations:

1. **Application ZIP checker (the browser page):** you give it a ZIP of source code. It reads a limited set of files, searches for known security-method names, and shows the file and line where each name appears. It does not run the app, understand every program, prove a match is active, or change/encrypt files. Think of its results as “places for a developer to inspect,” not a pass/fail safety verdict. It currently focuses on Java and selected settings files.
2. **Migration planner (the Python model):** you give it a table (CSV) describing security equipment or services, such as the algorithm in use, importance, deadlines, and estimated work. It uses rules and assumed numbers to suggest a migration order and schedule. This is a simulation, not a learned AI model, measured forecast, or cryptography implementation.

The `legacy_enterprise_system` folder contains small examples of older encryption/signature code and a sample equipment inventory. The planner can import that inventory, but it does not inspect the Java/Python source inside the folder. The ZIP checker is the separate part that looks through an application archive. Their shared topic is future quantum-resistant security, but their inputs and outputs are different.

### A few terms in plain English

- **Quantum-resistant / post-quantum:** methods designed to resist attacks from future large quantum computers. This does not mean an app has been changed or is safe just because a report uses the term.
- **Public-key method:** a way for computers to set up a shared secret or verify a signature. Names such as RSA, ECDH, and ECDSA can appear in code even when that code is only a lesson or test.
- **ML-KEM:** a newer way for two computers to agree on a secret key. It does not itself encrypt all of the application’s stored data.
- **ML-DSA:** a newer way to make and check digital signatures. It has a different job from ML-KEM.
- **Hash / password protection / AES:** separate security jobs. They are not all replaced by ML-KEM or ML-DSA.
- **Match / finding:** a name or pattern the ZIP checker noticed. A person must inspect the surrounding code to decide whether it matters.
- **Risk score (QES):** a number calculated from chosen inputs and weights. It is a way to compare planning scenarios, not a measured probability of an attack or a security guarantee.
- **CSV inventory:** a spreadsheet-like text file describing systems and their security details. The planner reasons from those rows; it does not discover the details itself.

### How to understand a ZIP-check result

Start with **Where it appears**: app/settings, test code, or a lesson/example. Then open the file at the shown line and ask whether that code is actually used by the running application. Look at the plain explanation and suggested next step, then have a developer confirm it. A result of zero matches only means this version did not recognize a name in the file types it reads; it is not proof of safety. The ZIP is reviewed locally, is not executed, and the scan does not encrypt or rewrite it.

For a banking or healthcare system, do not use this first-pass scan as a security decision or certification. A stronger review needs the relevant source and dependency inventory plus deployment evidence: live TLS/protocol settings, certificates and key roles, HSM or cloud key-service configuration, vendor-managed components, and how long sensitive records must remain secret. Do not include private keys, passwords, tokens, or real patient/customer data in an archive. NIST's transition guidance recommends discovering and inventorying cryptography across applications, services, protocols, keys, and dependencies; this project currently covers only part of that picture ([NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final), [NIST NCCoE migration FAQ](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/)).

## Relationship and scope

The sibling `legacy_enterprise_system` folder contains four illustrative cryptography classes, a TLS configuration example, and a seven-record HSM inventory. It is not a running enterprise server. Running a class file directly produces no output.

The nested `pq_migration_project` folder contains a deterministic, rule-based simulation: synthetic inventory generation, weighted risk scores, strategy selection and capacity-constrained scheduling. It is not trained machine learning and does not execute a post-quantum migration. Previously these folders had no data connection. `import_legacy.py` now adapts the HSM CSV into a planning scenario and records every assumed planning field in a companion JSON file. It does not scan Python code, binaries, certificates or live TLS.

## Run in VS Code (Windows PowerShell)

Open `migration.code-workspace` in VS Code. Install Microsoft's Python extension if needed. Select **Python: Select Interpreter**, then choose `pq_migration_project\venv\Scripts\python.exe` in the outer project folder. The workspace config uses that shared environment for both folders.

### Open the local ZIP-check dashboard

In VS Code, open **Terminal → New Terminal** and run this from the outer project folder:

```powershell
.\venv\Scripts\python.exe pq_migration_project\dashboard.py
```

Keep that terminal running, then open <http://127.0.0.1:8765> in a browser. Choose **See an example with WebGoat** for a sample, or choose your own application ZIP and select **Check this application**. The page lists the files it read, names it noticed, where each name appears, and a suggested question or next step. The **What does this mean?** button explains an individual row. The report buttons save Markdown (readable text), JSON (structured data), and CSV (a spreadsheet review list). Press **Ctrl+C** in the VS Code terminal to stop the local page.

Only upload source archives you are authorized to inspect. This local dashboard reads ZIP files on your computer; it does not run the app, send the ZIP to a cloud service, or modify/encrypt the app. Its scan is limited to supported Java and settings patterns. For another language, compiled program, or actual deployment, a developer must investigate beyond this first-pass search.

Start a terminal in the outer `C:\Users\admin\Downloads\pq_migration_project` folder. No virtual-environment activation or execution-policy change is necessary:

```powershell
# Only needed if recreating the existing environment:
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# Main demonstration and regression tests:
.\venv\Scripts\python.exe pq_migration_project\run_demo.py
.\venv\Scripts\python.exe ..\legacy_enterprise_system\run_demo.py
.\venv\Scripts\python.exe -m unittest discover -s pq_migration_project -p "test_*.py" -v
.\venv\Scripts\python.exe -m unittest discover -s ..\legacy_enterprise_system -p "test_*.py" -v

# Plan a supplied CSV and export inspectable per-asset results:
.\venv\Scripts\python.exe pq_migration_project\run_on_csv.py --json reports\demo_plan.json
.\venv\Scripts\python.exe pq_migration_project\run_on_csv.py pq_migration_project\dataset\large_estate_10000.csv
.\venv\Scripts\python.exe pq_migration_project\run_on_csv.py pq_migration_project\dataset\all_20_estates.csv --seed 7

# Connect the legacy HSM inventory to the planner:
.\venv\Scripts\python.exe pq_migration_project\import_legacy.py ..\legacy_enterprise_system\hsm_cryptographic_inventory.csv
.\venv\Scripts\python.exe pq_migration_project\run_on_csv.py pq_migration_project\dataset\legacy_scenario.csv 10 --json reports\legacy_plan.json

# Regenerate figures and scaling results (may take several minutes):
.\venv\Scripts\python.exe pq_migration_project\figs.py
.\venv\Scripts\python.exe pq_migration_project\run_large_test.py
```

Use **Run and Debug** for the supplied demo, CSV planner and test configurations. The legacy input/output demo prints sample inputs, decrypted outputs and signature verification. `test_crypto.py` additionally checks tampering.

## What was corrected

- CSV validation rejects empty inventories, duplicate IDs, missing columns, malformed booleans, invalid ranges, unsupported labels, dangling dependencies and dependency cycles. Select a seed for the combined 20-estate dataset.
- One-to-three-asset inventories no longer fail percentile calculations.
- Unfinished work and unreached thresholds are `inf` internally, `not reached` in the CSV CLI, and `null` in exported JSON. `done` contains only assets completed within the horizon. Zero/invalid capacity is rejected.
- Lead time is a minimum elapsed duration from the first allocation, concurrent with effort. Completion is the later of effort completion and the lead-time end. Dependencies must complete before dependent work starts.
- Deadline misses count positive deadlines that have elapsed within the simulation horizon. Already-at-risk assets (X >= Z) and unresolved future deadlines are separate fields.
- Criticality ordering uses a tuple, so large IDs cannot override criticality.
- Signing/foundation assets cannot receive a tunnel or TLS gateway as a signature replacement; storage assets cannot receive a transit tunnel. RSA-1024, RSA-4096 and ECDSA-P384 are accepted with explicitly heuristic urgency scores.
- Plot output directories are created. The illustrative CLI chart no longer claims 400 executed handshake tests or a configured rollback tag.
- Vault decryption, ticket decryption and signature verification enable input/output validation. Vault keys must be 32 bytes.
- Session frames now use AES-256-GCM and HKDF-derived session keys, supporting arbitrary message lengths and detecting alteration. The frame format changed from CBC to GCM and is incompatible with any existing CBC consumer. `derive_session_secret` still returns raw ECDH output; use `derive_session_key` for encryption.

## Is the model correct?

Software tests can check calculation and scheduling behavior. They cannot establish that these predictions match a real enterprise. The QES weights, relative algorithm urgency, assumed quantum horizon Z=12 years, costs, latency penalties and protection gains have not been calibrated against operational data. A gain of 0.80 is a model coefficient, not a measured 80% security guarantee. Strategy selection is greedy, not a proven global optimum. Baselines prefer native upgrade with replacement fallback; they are not universally representative migration programs.

QES = 100*(0.35*M + 0.20*S + 0.20*E + 0.15*A + 0.10*C), where M clips 0.5+(X+lead-Z)/20, S caps X/25, E is exposure, A is a heuristic algorithm score, and C is criticality/5. Increased retention, exposure or criticality should increase the score. For comparisons, all methods use the same QES calculated with the selected strategy's lead time. Effort is in person-weeks, capacity in person-weeks/month, lead and retention in years, and completion in months.

The HSM importer includes five public-key records and excludes AES-256/SHA-512 from this public-key model. It preserves all seven source rows in the audit JSON. Its X=10, c=8, criticality=3, internal exposure, no source/vendor support and empty dependencies are assumptions, not discoveries. Review them before interpreting results. RSA-1024 is restricted to native upgrade/replacement and still needs a separate classical-security priority; the current QES does not adequately represent all classical risks.

Existing `output_console.txt`, `output_large_test.txt`, `output_images/`, and derived columns in bundled datasets are historical snapshots from the old model. Do not use them as validation of the corrected model. Loading a CSV recalculates derived values. Fresh charts are under `pq_migration_project/figs/`. An infinite mean means at least one run did not reach the target; its standard deviation is undefined.

## Work still needed for a production or research claim

1. Obtain owner-reviewed costs, retention, criticality, protocol usage, signing roles, vendor support and a dependency graph. Add a specific cryptographic-purpose field: an RSA label alone cannot distinguish signing from encryption.
2. Validate strategy applicability, gateway trust boundaries and protection gains with the actual architecture. Calibrate the scoring model and compare schedules to measured migration effort; report sensitivity and uncertainty instead of asserting accuracy.
3. Implement real PQ key establishment and signatures with maintained, tested libraries and supported endpoints. NIST's standards distinguish ML-KEM (FIPS 203) from ML-DSA/SLH-DSA signatures (FIPS 204/205): https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/
4. Add peer authentication, persistent protected key storage, rotation, replay protection, protocol versioning and interoperability/rollback testing. Current objects generate ephemeral in-memory keys. ECDH and RSA/ECDSA remain classical; AES-GCM does not make ECDH post-quantum secure. RSA-OAEP with SHA-256 and RSA-2048 accepts at most 190 bytes. Raw SHA-256 is not password storage.
5. Replace the intentional RSA-1024 legacy fixture for real use. The TLS file is an illustrative INI-style configuration, not directly deployable Nginx/OpenSSL configuration. Handshake figures are analytical estimates, not captured measurements.

This is now a more testable planning prototype; production deployment and empirical model validation require those external inputs and integrations.

Setup status from this review: the local `venv` dependency download stalled and was stopped. Install requirements in your VS Code terminal before running with it. Tests and both demos were verified using an available Python 3.12 runtime; see `reports/VALIDATION.md` for exact checks and limitations. The scale test completed up to 50,000 assets; charts still need regeneration.

## Application ZIP input

See [APPLICATION_INPUT.md](APPLICATION_INPUT.md) for the new local ZIP scanner and the completed WebGoat assessment. Run `venv\Scripts\python.exe pq_migration_project\scan_application.py inputs\WebGoat-main.zip --output reports\webgoat`. The scanner produces source evidence and an incomplete review worksheet, not an automatic security certification or an encrypted application. The project environment now has NumPy available and passed 24 planner/scanner tests during this follow-up; the earlier installation note describes the previous review.
