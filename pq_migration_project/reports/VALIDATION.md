# Validation results — 18 November 2026

The available bundled Python runtime was used while the project's dependency download was pending.

- Planner regression suite: 15 tests passed.
- Legacy cryptography suite: 4 tests passed.
- Python source compilation: passed.
- `run_demo.py`: completed the demo and comparisons across 20 seeds.
- `run_on_csv.py`: completed on the bundled 400-record and 10,000-record inventories.
- HSM adapter: imported 5 public-key records and retained all 7 original records in the assumptions audit. RSA-1024 is restricted to native upgrade/replacement.
- Exported JSON uses null for outcomes not reached, rather than non-standard Infinity/NaN values.

## Selected results

These are model outputs with assumed parameters, not measured security outcomes.

| Scenario | Full-plan effort (person-weeks) | Completed by month 120 | Unfinished | Observed positive-deadline misses |
|---|---:|---:|---:|---:|
| Bundled 400-row CSV, capacity 60 | 3285.2 | 363 | 37 | 60 |
| Bundled 10,000-row CSV, capacity 1500 | 79927.4 | 9503 | 497 | 1626 |
| Imported 5-record HSM scenario, capacity 10 | 88.0 | 5 | 0 | 3 |

The HSM scenario finishes at month 54 under assumed no-source/no-vendor support and default costs/lifetimes. These assumptions need owner review. It is not an assessment of the actual applications.

The generated seed-7 demo has effort about 3298 rather than the bundled CSV's 3285.2 because bundled CSV fields are rounded. In particular, rounding real-time sensitivity across the 0.9 feasibility cutoff can change a strategy. Generated and CSV estates should not be treated as identical exact-precision inputs.

Across 20 generated estates, the full strategy produced 63.0 +/- 8.2 observed misses, versus 129.9 +/- 9.0 for inventory-order native/replacement under the corrected simulation. All-completed time was not reached in at least one run for every method. This comparison does not establish real-world superiority.

## Interpretation

Tests check expected behavior for known inputs, monotonic score/curve behavior, capacity bounds, dependency order, malformed data rejection, horizon censoring, lead times, deterministic generation, signature verification and tamper detection. They are not exhaustive proofs or independent validation of the model's security assumptions. The existing historical screenshots/text files predate these fixes.

## Environment note

Regression tests were run with Python 3.12.14, NumPy 2.3.5 and cryptography 50.0.1 from the available Codex runtime. The supplied project environment is Python 3.14.3. Dependency download into it stalled, including a retry against the official package index. Therefore the VS Code project environment and chart regeneration are not yet verified. Use the README installation command in your VS Code terminal before selecting that environment.

## Completed scale check

`run_large_test.py` completed all five methods at 400, 2,000, 10,000 and 50,000 assets. The 50,000-asset experiment took about 110 seconds in this runtime. The script regenerated `dataset/large_estate_10000.csv` and `dataset/scale_test_results.csv`; the latter is current, unlike the old text/image snapshots. The 10,000-row CLI result above was collected before regeneration. Input fields are generated from the same seed, while derived fields now reflect corrected strategy selection.

Both stalled pip attempts were stopped; no dependency installer was left running. The local virtual environment still contains only pip. Chart generation was not executed because matplotlib is unavailable. The legacy visible input/output demo completed successfully.
