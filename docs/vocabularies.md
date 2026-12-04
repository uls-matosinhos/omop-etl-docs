# Vocabularies

## Standard vocabularies

Standard concepts come from an **OHDSI Athena** vocabulary release
(current release: `v20260829`), loaded into the CDM vocabulary tables
(`CONCEPT`, `CONCEPT_RELATIONSHIP`, `CONCEPT_ANCESTOR`, `DRUG_STRENGTH`, …).

CPT4 is not included in the current load (it requires the UMLS reconstitution
step); it will be added in a future vocabulary reload.

## Local source codes

Source codes that have no Athena vocabulary (local catalogues of the source
systems: e.g. laboratory tests, local drug codes, consultation types) are handled as follows:

1. Each distinct local code is registered as a **local concept** (non-standard,
   `concept_id` ≥ 2 000 000 000) in a site vocabulary, so the original code is
   kept and traceable.
2. Local codes are mapped to standard concepts through
   `SOURCE_TO_CONCEPT_MAP`, loaded from a curated mapping release (v5, 72,708 source codes) maintained by the ETL team
   together with ULSM clinicians and published as a versioned site vocabulary
   release.
3. Each clinical job resolves its `*_concept_id` from that map; codes without a
   curated mapping get `concept_id = 0` and keep their `*_source_value`.

## Source vocabularies used directly

| Source code system | Used for |
|---|---|
| ICD-9 / ICD-10 | hospital diagnoses and procedures |
| ICPC-2 | primary care problems |
| CHNM (Portuguese national medicinal product code) / ATC | drugs |
| LOINC (where available) | laboratory tests |
