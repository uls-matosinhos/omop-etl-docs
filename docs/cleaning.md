# Derived tables and cleaning

The following steps run after the clinical tables are loaded.

## Observation period

One observation period per person, from the earliest visit start date to the
latest visit end date of that person in `VISIT_OCCURRENCE`. See [OBSERVATION_PERIOD](cdm/observation_period.md).

## Cleaning rules

- **Persons without an observation period** (no visit in the CDM) are removed,
  as required by the CDM.
- **Records without a person** (referring to a person not in `PERSON`) are removed.
- **Records with a future date** are removed.
- **Duplicates**: a person or death present in more than one source system is kept once.

## Eras

`CONDITION_ERA` and `DRUG_ERA` are derived with the standard OHDSI era algorithms
(30-day persistence window); drug exposures are rolled up to their RxNorm ingredient
through `CONCEPT_ANCESTOR`. Eras are rebuilt after every reload of the clinical tables.
See [CONDITION_ERA](cdm/condition_era.md) and [DRUG_ERA](cdm/drug_era.md).
