# DRUG_ERA

## `to_drug_era`

**Reads:** `omop_cdm_ohdsi.drug_exposure`

Derive DrugEra rows by collapsing raw DrugExposure records into continuous windows.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `drug_exposure.person_id` |  |
| `drug_concept_id` |  | constant / default |
| `drug_sub_exposure_start_date` |  | constant / default |
| `drug_era_end_date` |  | min("cteEndDates".end_date) |
| `drug_exposure_count` |  | constant / default |
| `days_exposed` |  | constant / default |
