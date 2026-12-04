# PROCEDURE_OCCURRENCE

## `sgd_blo_registo_to_procedure_occurrence`

**Reads:** `sgd.blo_reg_acir`, `sgd.blo_registo`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `procedure_occurrence_id` | `sgd.blo_registo.blo_num_reg` |  |
| `person_id` | `person.person_id` |  |
| `procedure_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_date` | `sgd.blo_registo.dta_intervencao` |  |
| `procedure_end_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_date` | `sgd.blo_registo.dta_intervencao` |  |
| `procedure_type_concept_id` |  | constant / default |
| `quantity` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `procedure_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_datetime` | `sgd.blo_registo.dta_intervencao` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_datetime` | `sgd.blo_registo.dta_intervencao` |  |
| `procedure_source_value` | `sgd.blo_reg_acir.cod_verdiag` |  |
| `procedure_source_value` | `sgd.blo_reg_acir.cod_interv_cirurgica` |  |
| `procedure_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |

## `sgd_ide_proc_doente_to_procedure_occurrence`

**Reads:** `sgd.ide_proc_doente`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `procedure_occurrence_id` | `sgd.ide_proc_doente.num_acto_medico` |  |
| `person_id` | `person.person_id` |  |
| `procedure_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_date` | `sgd.ide_proc_doente.dta_acto_medico` |  |
| `procedure_end_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_date` | `sgd.ide_proc_doente.dta_acto_medico` |  |
| `procedure_type_concept_id` |  | constant / default |
| `quantity` | `sgd.ide_proc_doente.quantidade` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `procedure_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_datetime` | `sgd.ide_proc_doente.dta_acto_medico` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_datetime` | `sgd.ide_proc_doente.dta_acto_medico` |  |
| `procedure_source_value` | `sgd.ide_proc_doente.cod_verdiag` |  |
| `procedure_source_value` | `sgd.ide_proc_doente.cod_acto_medico` |  |
| `procedure_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |

## `sgd_ide_rad_doente_to_procedure_occurrence`

**Reads:** `sgd.ide_rad_doente`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `procedure_occurrence_id` | `sgd.ide_rad_doente.num_acto_medico` |  |
| `person_id` | `person.person_id` |  |
| `procedure_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_date` | `sgd.ide_rad_doente.dta_acto_medico` |  |
| `procedure_end_date` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_date` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_date` | `sgd.ide_rad_doente.dta_acto_medico` |  |
| `procedure_type_concept_id` |  | constant / default |
| `quantity` | `sgd.ide_rad_doente.quantidade` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `procedure_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_datetime` | `sgd.ide_rad_doente.dta_acto_medico` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_start_date` |  |
| `procedure_end_datetime` | `visit_occurrence.visit_end_date` |  |
| `procedure_end_datetime` | `sgd.ide_rad_doente.dta_acto_medico` |  |
| `procedure_source_value` | `sgd.ide_rad_doente.cod_acto_medico` |  |
| `procedure_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `procedure_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |

## Cleaning

- `del_procedures_with_no_person` — Delete ProcedureOccurrence rows that reference a non-existent person.
- `del_procedures_with_future_date` — Delete ProcedureOccurrence rows whose date is in the future.
- `del_procedures_before_birth` — Delete ProcedureOccurrence rows dated before the person's birth.
