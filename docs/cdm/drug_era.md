# DRUG_ERA

## `to_drug_era`

**Reads:** `omop_cdm_ohdsi.drug_exposure`

Derive DrugEra rows by collapsing raw DrugExposure records into continuous windows.

Implements the standard OHDSI drug-era algorithm described at
https://ohdsi.github.io/CommonDataModel/sqlScripts.html#Drug_Eras.

The algorithm:

1. Resolves each drug exposure to its RxNorm **ingredient** concept via
   CONCEPT_ANCESTOR, filtering to ``vocabulary_id = 'RxNorm'`` and
   ``concept_class_id = 'Ingredient'``.
2. Imputes a missing ``drug_exposure_end_date`` from ``days_supply`` or, if
   that is also absent, defaults to start date + 1 day.
3. Applies a 30-day persistence window – exposures separated by ≤ 30 days
   are merged into a single era.
4. Calculates ``gap_days`` (total days within the era not covered by any
   individual exposure) and ``drug_exposure_count`` for each final era.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `drug_exposure.person_id` |  |
| `drug_concept_id` |  | constant / default |
| `drug_sub_exposure_start_date` |  | constant / default |
| `drug_era_end_date` |  | min("cteEndDates".end_date) |
| `drug_exposure_count` |  | constant / default |
| `days_exposed` |  | constant / default |
