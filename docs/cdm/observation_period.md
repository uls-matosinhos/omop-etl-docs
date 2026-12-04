# OBSERVATION_PERIOD

## `to_observation_period`

**Reads:** `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.death`

Derive ObservationPeriod rows from VisitOccurrence data.

Groups VISIT_OCCURRENCE by ``person_id`` and computes the earliest visit
start date and latest visit end date to define a single observation period
per person. The end date is then CLAMPED - see below.

This is a simplified derivation; more advanced implementations may
produce multiple observation periods per person when gaps in visit
coverage exceed a configurable threshold.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` |  | constant / default |
| `start_date` |  | constant / default |
| `end_date` |  | constant / default |
| `death_date` |  | constant / default |

## Cleaning

- `del_persons_with_no_observation_period` — Delete Person rows that have no matching ObservationPeriod.
