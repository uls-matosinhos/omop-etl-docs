# CONDITION_ERA

## `to_condition_era`

**Reads:** `omop_cdm_ohdsi.condition_occurrence`

Derive ConditionEra rows by collapsing ConditionOccurrence records into continuous windows.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `condition_occurrence.person_id` |  |
| `condition_concept_id` | `condition_occurrence.condition_concept_id` |  |
| `condition_start_date` | `condition_occurrence.condition_start_date` |  |
| `era_end_date` |  | min("cteCondEndDates".end_date) |
