# Public application scanner benchmark

Ten public GitHub repositories. Where GitHub metadata was available, scans use the recorded commit SHA; where the API was rate-limited, scans use the named branch snapshot at download time. The scanner read archives only; it did not build or execute the applications.

This is a coverage/behavior check, **not a ground-truth accuracy study or security audit**. A zero is not a safe result. The current scanner is focused on Java calls and selected settings; indirect library use, runtime settings, live endpoints and unsupported languages are not assessed.

| Repository | Type | Stack | Status | Files read | Java files | Findings | Note |
|---|---|---|---|---:|---:|---:|---|
| apache/fineract | Banking platform | Java | SCANNED | 8019 | 7400 | 7 | Occurrences found; each requires source and deployment review. |
| openmrs/openmrs-core | Healthcare records platform | Java | SCANNED | 1773 | 1479 | 7 | Occurrences found; each requires source and deployment review. |
| hapifhir/hapi-fhir-jpaserver-starter | Healthcare interoperability server | Java | SCANNED | 149 | 109 | 0 | Supported files were read but no recognized patterns matched; this is not a safety result. |
| dhis2/dhis2-core | Public-health information system | Java | SCANNED | 7078 | 6661 | 24 | Occurrences found; each requires source and deployment review. |
| jpos/jpos | Payments transaction framework | Java | SCANNED | 1249 | 1172 | 24 | Occurrences found; each requires source and deployment review. |
| spring-projects/spring-petclinic | Healthcare demo application | Java | SCANNED | 77 | 50 | 0 | Supported files were read but no recognized patterns matched; this is not a safety result. |
| apache/ofbiz-framework | Business / finance ERP | Java | SCANNED | 2329 | 1220 | 18 | Occurrences found; each requires source and deployment review. |
| keycloak/keycloak | Identity and access platform | Java | SCANNED | 9731 | 8750 | 164 | Occurrences found; each requires source and deployment review. |
| openemr/openemr | Healthcare records platform | PHP | SCANNED | 13 | 0 | 0 | Supported files were read but no recognized patterns matched; this is not a safety result. |
| juice-shop/juice-shop | Intentionally vulnerable training shop | JavaScript / TypeScript | SCANNED | 108 | 0 | 0 | Supported files were read but no recognized patterns matched; this is not a safety result. |

## How to read these numbers

A finding is a source-code match for a cryptography-related pattern, not a confirmed vulnerability. This run produced 244 matches across the ten archives. Six projects had at least one match and four had no recognized match. Matches include tests (and, for training repositories, examples) and may repeat one underlying component. The per-project JSON and review CSV show the category and file context.

The four zero-match rows do not mean “quantum safe.” In particular, this scanner recognizes Java and selected configuration files, not PHP or JavaScript/TypeScript. OpenEMR had 0 Java files scanned and Juice Shop had 0 Java files scanned, so their zero counts say nothing about crypto code in those languages. The other zero-match Java projects also mean only that the current patterns did not match.

“Possible future update” should mean an observed classical public-key use that a reviewer may need to plan for, not an automatic replacement recommendation. “Other methods to review” includes symmetric encryption, hashes/MACs, password storage and TLS settings; those have different post-quantum migration steps. Dynamic algorithm choices remain unknown until the application runs with its actual configuration.

Each scanned project has its own `assessment.md`, `assessment.json`, and review CSV in the report directory listed in `results.csv`. A `NOT_SCANNED` result means the archive could not be assessed (for example, size or access limits); it is not zero findings.

No repository code was executed. Upstream repository license and security status remain the responsibility of their maintainers and reviewers.
