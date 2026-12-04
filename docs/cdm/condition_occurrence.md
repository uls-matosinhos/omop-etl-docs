# CONDITION_OCCURRENCE

## `sgd_sys_diagnosticos_doente_to_condition_occurrence`

**Reads:** `sgd.sys_diagnosticos_doente`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `condition_occurrence_id` | `sgd.ide_hospitalar.num_ident_regional` |  |
| `person_id` | `person.person_id` |  |
| `condition_start_date` |  | constant / default |
| `condition_type_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `condition_start_datetime` |  | constant / default |
| `condition_source_value` |  | constant / default |
| `condition_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `condition_status_source_value` |  | constant / default |
| `condition_status_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_status_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_cli_problemas_to_condition_occurrence`

**Reads:** `sinus.cli_problemas`, `omop_cdm_ohdsi.person`, `sinus.car_cartao_ut`, `sinus.idu_ident_ut`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `condition_occurrence_id` | `sinus.cli_problemas.num_problema` |  |
| `condition_occurrence_id` | `sinus.cli_problemas.num_sequencial` |  |
| `person_id` | `person.person_id` |  |
| `condition_start_date` | `sinus.cli_problemas.dta_problema` |  |
| `condition_start_date` | `sinus.cli_problemas.dta_activo` |  |
| `condition_start_date` | `sinus.cli_problemas.dta_registo` |  |
| `condition_type_concept_id` |  | constant / default |
| `condition_status_concept_id` |  | constant / default |
| `visit_occurrence_id` |  | constant / default |
| `condition_start_datetime` | `sinus.cli_problemas.dta_problema` |  |
| `condition_start_datetime` | `sinus.cli_problemas.dta_activo` |  |
| `condition_start_datetime` | `sinus.cli_problemas.dta_registo` |  |
| `condition_source_value` | `sinus.cli_problemas.cod_icpc` |  |
| `condition_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |

## `sinus_cli_prog_consultas_to_condition_occurrence`

**Reads:** `sinus.cli_prog_consultas`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `condition_occurrence_id` | `sinus.cli_prog_consultas.cli_prog_consulta_id` |  |
| `person_id` | `person.person_id` |  |
| `condition_start_date` | `sinus.cli_prog_consultas.dta_registo` |  |
| `condition_type_concept_id` |  | constant / default |
| `condition_status_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `condition_start_datetime` | `sinus.cli_prog_consultas.dta_registo` |  |
| `condition_source_value` | `sinus.cli_prog_consultas.cod_icpc` |  |
| `condition_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `condition_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |

## Cleaning

- `del_conditions_with_no_person` — Delete ConditionOccurrence rows that reference a non-existent person.
- `del_conditions_with_future_date` — Delete ConditionOccurrence rows whose start or end date is in the future.
- `del_conditions_before_birth` — Delete ConditionOccurrence rows starting before the person's birth.
