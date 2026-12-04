# EPISODE

## `sgicm_ph_prescricoes_to_episode`

**Reads:** `sgicm.ph_prescricoes`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`

Maps protocol / combination-regimen lines of the inpatient/hospital pharmacy prescriptions (sgicm.ph_prescricoes + sgicm.ph_med_pres, ph_med_pres.medicamento prefixed PROTOCOL_MEDICAMENTO_PREFIX "0900", chnm NULL/0) to OMOP EPISODE (regimen level, OHDSI Oncology OnRamp). sgicm_ph_prescricoes_to_drug_exposure EXCLUDES these lines; this job is their destination. Joins, filters, dates, person, visit and id_modulo are a COPY of that drug job (parity-tested).

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm.ph_prescricoes.t_episodio` |  |
| `episode_id` | `sgicm.ph_med_pres.linha` |  |
| `episode_id` | `sgicm.ph_med_pres.prescricao` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## `sgicm_ph_prescricoes_amb_to_episode`

**Reads:** `sgicm.ph_prescricoes_amb`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`

Maps protocol / combination-regimen lines of the AMBULATORY pharmacy prescriptions (sgicm.ph_prescricoes_amb + sgicm.ph_med_pres, medicamento prefixed PROTOCOL_MEDICAMENTO_PREFIX "0900") to OMOP EPISODE (regimen level, OHDSI Oncology OnRamp). sgicm_ph_prescricoes_amb_to_drug_exposure EXCLUDES these lines; this job is their destination. Joins, filters, dates, person, visit and id_modulo are a COPY of that drug job (parity-tested). Modelling decisions are those of sgicm_ph_prescricoes_to_episode (one episode per line, PRESCRIBED not administered = type 32838, regimen via STC of SgicmPrescProtocoloSemanticKey, no STC row = episode with episode_object_concept_id = 0 (owner decision, mirrors drug_exposure's unmapped-code convention), no EPISODE_EVENT, episode_number per person within this job's rows), except:

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `amb_candidates.t_episodio` |  |
| `episode_id` | `sgicm.ph_med_pres.linha` |  |
| `episode_id` | `sgicm.ph_med_pres.prescricao` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## `sgicm_ph_cito_preparacao_to_episode`

**Reads:** `sgicm.ph_cito_preparacao`, `sgicm.ph_cito_protocolo_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.drug_exposure`

Maps cytotoxic protocol treatment courses from the GlinTTHS cytotoxic module to the OMOP Episode table (OMOP Oncology Extension). One EPISODE row = one treatment REGIMEN course of one patient: a run of administration sessions (sgicm.ph_cito_preparacao) of one mapped regimen. Each session's drug_exposure rows are linked to their episode by sgicm_ph_cito_preparacao_to_episode_event.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm_cito_flagged.id_modulo` |  |
| `person_id` | `sgicm_cito_flagged.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## Cleaning

- `del_episodes_with_no_person` — Delete Episode rows that reference a non-existent person.
