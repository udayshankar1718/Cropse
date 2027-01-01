# Data validation policy

## Automated structural checks implemented

- Raw source files are retained; cleaning writes to processed paths.
- CSV headers are normalized in processed copies and text whitespace is trimmed. Duplicates are reported, not silently deleted.
- Validation reports missing values, empty data, duplicate full rows/standard IDs, missing source provenance, invalid latitude/longitude bounds and synthetic row leakage.
- Only passing non-empty files are copied to `datasets/validated/`.
- The importer accepts validated paths only, checks source columns and synthetic flags, hashes file bytes, and imports records in a database transaction. Unique source/version and version/record constraints prevent accidental repeat insertion.

## Not yet checked automatically

Units and conversions, plausible nutrient ranges, test method compatibility, date coverage, district/mandal/village membership, coordinate-to-boundary matches, outlier decisions, licensing, crop synonym correctness, image labels, near duplicates, reviewer credentials and agronomic applicability all require domain-specific rules and authoritative reference files. A “PASS” means structural checks passed, not that the dataset is scientifically validated.

The ICAR-IISS 2026 CSV has 58 unique state/district keys (26 Andhra Pradesh and 32 Telangana), with source URL, publication date, basis and kg/ha nutrient fields on every row. Its SHA-256 and scope are recorded in `datasets/metadata/icar_iiss_gfr_2026.json`. Values were transcribed from the official PDF; an independent agronomist spot-check is still pending. Structural checks do not verify every transcription against the publication.

## Promotion rule

No file becomes an operational recommendation source merely because it imported. Keep source review and agronomist approval explicit. Synthetic records remain outside raw/processed/validated and are not imported by the provided registry command.
