# Data dictionary

All CSV headers are in `datasets/raw/` and documented here. Empty templates contain zero observations. Preserve source-native fields and units; add normalized columns instead of overwriting source values.

## Common conventions

- `*_id`: source or local stable identifier; never derive a field observation ID from row position when an original ID exists.
- `state`, `district`, `mandal`, `village`: source spelling plus a future canonical geography key; do not silently fuzzy-map names.
- `latitude`, `longitude`: decimal degrees, WGS84 only when the source confirms that datum.
- `date`, `testing_date`, `observation_date`: ISO 8601 date; timestamps should include UTC offset.
- `value`, `*_value`, `*_min`, `*_max`, `rate`: numeric measurement with adjacent `unit` fields. Preserve original and standardized units separately.
- `source_key`, `source_url`: refer to the source inventory and exact dataset/resource query, not an institution homepage alone.
- `is_synthetic`: boolean; synthetic rows belong only under `datasets/synthetic/` and may never be promoted/imported as validated evidence.
- `verification_status`: controlled workflow value such as `unreviewed`, `source_checked`, `agronomist_reviewed`, `rejected`; this is not a claim of scientific validity.

## Soil

- `soil_health_observations.csv`: one measured parameter per source observation; keep method, lab, test date, original record ID, original unit/value and normalized unit/value. Parameters include pH, EC, OC, available N/P/K, S, Zn, Fe, Cu, Mn and B. Soil test card details can have method-specific units; pH is dimensionless.
- `soil_reference_ranges.csv`, `soil_nutrient_references.csv`: literature classifications, explicitly separate from lab observations; include method, region, date, source and reviewer.
- `soil_types.csv`, `soil_region_mapping.csv`: generalized mapping is not a plot test. Geometry/datum/source must be documented.

## Crop and fertilizer

- `crop_master.csv`, `crop_varieties.csv`: stable crop/variety identities and names.
- `crop_suitability.csv`, `crop_climate_requirements.csv`, `crop_soil_requirements.csv`, `crop_season_calendar.csv`: recommendation evidence and range context. Every criterion must retain regional source and date.
- `crop_production_history.csv`: historical statistics only; units and provisional/final status are required.
- `organic_fertilizers.csv` and `organic_fertilizer_composition.csv`: measured batch composition and generalized reference values must be distinguished in `measured_or_reference`.
- `organic_application_guidelines.csv`, `fertilizer_application_guidelines.csv`: only source-backed, region/crop/context-specific rates may be used.
- `chemical_fertilizers.csv`, `fertilizer_composition.csv`: composition uses explicit nutrient convention, preferably N, P2O5 and K2O. Composition alone is not a dosage recommendation.
- `crop_nutrient_requirements.csv`: requirements are conditioned on region, season, yield target, soil test and irrigation, and cite an exact reference.
- `validated/fertilizer/district_gfr_ap_ts_2026.csv`: 58 manually transcribed ICAR-IISS district general recommendation rows for Andhra Pradesh and Telangana. Values are N, P2O5 and K2O nutrient rates in kg/ha, not product mass. Rice is not season-split; maize has kharif and rabi values. See `datasets/metadata/icar_iiss_gfr_2026.json`.

## Disease, weather and market

- `disease_metadata.csv` is a future intake contract for disease image manifests (not an observation table). Required fields include source identifier, license, crop, class, geographic origin and annotation status. Severity is nullable unless validated.
- `disease_management.csv`: symptoms and management must cite a dated authoritative reference; chemical guidance requires registered-product/local-label review.
- Weather files distinguish source `data_kind` (station observation, gridded/reanalysis, forecast). Never merge these semantic types without retaining that field.
- `market_prices.csv` and `market_arrivals.csv` retain reported date, location, commodity/variety, units, source and retrieval time. A reported market value is not a guaranteed future price.

## Database registry

- `dataset_sources`: organization, dataset identity, official URL, terms/license note.
- `dataset_versions`: source/version, relative file path, SHA-256, count, validation status and import time.
- `dataset_records`: stable record key, JSON payload and synthetic flag, linked to a dataset version. The registry is archival and does not itself authorize use by a decision engine.
