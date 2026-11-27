# OBSERVATION_PERIOD

## `to_observation_period`

**Reads:** `omop_cdm_ohdsi.visit_occurrence`

Derive ObservationPeriod rows from VisitOccurrence data.

Groups VISIT_OCCURRENCE by ``person_id`` and computes the earliest visit
start date and latest visit end date to define a single observation period
per person.  The ``period_type_concept_id`` is set to 32838
(*"Period while enrolled in insurance"* – the standard OMOP concept for
a period derived from EHR data).

This is a simplified derivation; more advanced implementations may
produce multiple observation periods per person when gaps in visit
coverage exceed a configurable threshold.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `visit_occurrence.person_id` |  |
| `start_date` | `visit_occurrence.visit_start_date` | min(visit_occurrence_1.visit_start_date) |
| `end_date` | `visit_occurrence.visit_end_date` | max(visit_occurrence_1.visit_end_date) |

## Cleaning

- `del_persons_with_no_observation_period` — Delete Person rows that have no matching ObservationPeriod.
