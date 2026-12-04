# OBSERVATION

## `note_ecog_to_observation`

**Reads:** `omop_cdm_ohdsi.note`

ECOG performance status grade (0-4) mined from free-text clinical notes, as a pre-coordinated OBSERVATION (OHDSI proposal, issue #651): the grade is the observation concept itself and there is NO value (value_as_concept_id and value_as_number stay NULL).

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `observation_id` |  | constant / default |
| `person_id` | `note.person_id` |  |
| `observation_date` |  | constant / default |
| `observation_type_concept_id` |  | constant / default |
| `value_as_number` |  | constant / default |
| `value_as_concept_id` |  | constant / default |
| `visit_occurrence_id` | `note.visit_occurrence_id` |  |
| `observation_datetime` |  | constant / default |
| `observation_source_value` |  | constant / default |
| `observation_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `observation_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `observation_source_concept_id` |  | 0 |

## Cleaning

- `del_observations_with_no_person` — Delete Observation rows that reference a non-existent person.
- `del_observations_with_future_date` — Delete Observation rows whose observation date is in the future.
- `del_observations_before_birth` — Delete Observation rows dated before the person's birth.
