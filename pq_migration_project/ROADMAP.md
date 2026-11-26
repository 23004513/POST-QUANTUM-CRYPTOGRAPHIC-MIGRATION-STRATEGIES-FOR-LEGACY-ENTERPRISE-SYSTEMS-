# Application-specific roadmap

## Provisional priority order

New scans include priority groups 1, 2, 3, etc. in dashboard tasks and both Markdown/JSON reports. Each group has source-derived reasons, exact locations, a conditional strategy and confirmations needed. This is migration preparation order, not a measured security risk or QES score.

Policy v1 ranks identifiable classical public-key operations before ambiguous key lifecycle work, while unresolved algorithms remain unranked pending confirmation. Within a tier, a directly annotated endpoint method is considered before a call without that clue. An annotation is not proof of internet reachability. Archive TLS settings are listed as context and do not affect a task without an established connection. Identified prerequisites inherit the earliest dependent tier and are handled first. Equal ready tasks stay tied; filenames, algorithm popularity and number of occurrences do not break ties. Cycles or missing prerequisites remain unranked.

Production deployment cannot be verified from this source-only input: the confirmed production section therefore states “No confirmed production PQ migration candidates.” Application paths are possible candidates only. Lessons/examples and tests have independent review orders. WebGoat is handled by the same rules as any other input. Optional verified-inventory QES planning and scheduling remain available separately.

Upload a source ZIP using the existing dashboard. The Migration roadmap & priority score section now creates work packages from detected public-key and unresolved calls. Expand a task to see its original file/line, algorithm, API, nearby redacted source, lexical method context, suggested changes, compatibility checks and regression tests.

The scanner currently recognizes Java JCA patterns and selected settings. It is not a Java compiler or a complete cryptographic inventory. The roadmap cannot discover code unsupported by the scanner.

Repeated findings in the same file, algorithm family and purpose form one work package. Different files and purposes remain separate unless evidence establishes a prerequisite. These groups are not claims about distinct deployed assets. Application/configuration, lesson/example/sample and test paths have separate sections; path classification cannot confirm production deployment. Teaching code must retain its learning objectives.

Purpose confidence refers to the API role, not security or exploit probability. Suggested replacements are conditional designs, not automatic source edits. Unresolved algorithms and ambiguous key lifecycle roles require confirmation before selecting a replacement.

The only automatic prerequisite inference recognizes direct local key-generator → generated key pair → signature initialization variable flow within a lexically recognized method. Reassignments invalidate this inference. It does not resolve cross-file calls, aliases, dynamic dispatch or external services. Sequence waves express these limited prerequisite edges, not business priority. Unrelated tasks have no implied relative priority.

QES and target dates remain **Needs confirmation** in source-only reports. Complete and review the existing Review CSV inventory, then use the existing `run_on_csv.py` planner for QES and capacity-based scheduling. No inventory values are invented from ZIP findings.

Downloads:

- Full assessment JSON includes `migration_roadmap` and original findings.
- Full assessment Markdown includes the roadmap.
- Standalone `migration_roadmap.json` and `migration_roadmap.md` are available from the roadmap section.
- Review CSV and the existing QES planner are preserved.

Older saved reports require a fresh scan to capture source snippets. ZIPs are read without executing, extracting or rewriting their application code. Quoted strings other than the matched algorithm and comments are removed from displayed source context; review exports before sharing source identifiers.

Validation: run `python -m unittest test_scan_application test_dashboard test_roadmap` from the inner Python package directory. Browser request regression tests use `node --test web/test_request.cjs`.

Version 1.2 displays priority tables instead of dependency-wave labels. PQ algorithm aliases and hash/HMAC calls are excluded from classical migration tasks. Older saved assessments require a fresh scan to apply corrected classification; original downloads are preserved.
