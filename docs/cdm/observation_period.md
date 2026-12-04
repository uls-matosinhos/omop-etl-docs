# OBSERVATION_PERIOD

## `to_observation_period`

**Reads:** `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.death`

Derive ObservationPeriod rows from VisitOccurrence data.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` |  | constant / default |
| `start_date` |  | constant / default |
| `end_date` |  | constant / default |
| `death_date` |  | constant / default |

## Cleaning

- `del_persons_with_no_observation_period` — Delete Person rows that have no matching ObservationPeriod.
