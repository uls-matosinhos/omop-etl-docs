# OBSERVATION

## `note_ecog_to_observation`

**Reads:** `omop_cdm_ohdsi.note`

ECOG performance status grade (0-4) mined from free-text clinical notes, as a
pre-coordinated OBSERVATION (OHDSI proposal, issue #651): the grade is the
observation concept itself and there is NO value (value_as_concept_id and
value_as_number stay NULL).

Companion of note_ecog_to_measurement: one row here and one there per accepted
mention, same regex hit, same person / date / visit. RUN ORDER: after every
*_to_note job. See sclinico_to_omop_falcon.com.ecog for what is accepted/rejected.

Fields:
  observation_concept_id  ONLY through the STC, one semantic key per grade
                          (each grade is a different concept):
                          'escala:grau/ecog:<0-4>/observation' -> SNOMED
                          'ECOG performance status - grade <n>'
                          (see docs/jobs.md for the five rows and ids).
                          No STC row -> 0.
  observation_id          note_id + KS.OBSERVATION.NOTE_ECOG: deterministic and
                          1:1 with the note.
  type concept            32858 'NLP'.

PRIVACY: observation_source_value is the fixed semantic key, never note text;
value_source_value is not written (NULL).

INCREMENTAL: same as note_ecog_to_measurement (note_date / observation_date,
overwrite_lag 30 days). A --no-incremental reload is REQUIRED after STC changes.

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
