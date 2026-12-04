# MEASUREMENT

## `sinus_cli_items_resultado_to_measurement`

**Reads:** `sinus.cli_items_resultado`, `sinus.mcdt_res_detalhe`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sinus.cli_items_resultado.cli_item_resultado_id` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `sinus.cli_items_resultado.data_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `sinus.cli_items_resultado.resultado` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `measurement_datetime` | `sinus.cli_items_resultado.data_registo` |  |
| `measurement_source_value` | `sinus.cli_items_resultado.outro_mcdt` |  |
| `measurement_source_value` | `sinus.cli_items_resultado.item_mcdt_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `unit_source_value` | `sinus.cli_items_resultado.item_mcdt_id` |  |
| `unit_source_value` | `sinus.cli_items_resultado.unidade` |  |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_cli_prog_registo_to_measurement`

**Reads:** `sinus.cli_prog_registo`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sinus.cli_prog_registo.prog_registo_id` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `sinus.cli_prog_registo.data_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `sinus.cli_prog_registo.valor` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `measurement_datetime` | `sinus.cli_prog_registo.data_registo` |  |
| `measurement_source_value` | `sinus.cli_prog_registo.tipo_dado_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_sys_diagnosticos_doente_metastasis_to_measurement`

**Reads:** `sgd.sys_diagnosticos_doente`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

Metastasis as a MEASUREMENT (OHDSI OnRamp / Oncology 'Cancer Modifier').

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sgd.sys_diagnosticos_doente.x_id` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `sgd.sys_diagnosticos_doente.dta_registo` |  |
| `measurement_datetime` | `sgd.sys_diagnosticos_doente.dta_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `visit_occurrence_id` |  | constant / default |
| `measurement_source_value` |  | constant / default |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, wrapper.value_as_concept_id, anon_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, wrapper.value_as_concept_id, anon_1.source_concept_id, 0) |

## `clinidata_dt_resultado_to_measurement`

**Reads:** `clinidata_sbe.dtresultado`, `clinidata_sbe.dtanalextra`, `clinidata_sbe.dtanalise`, `clinidata_sbe.dtdoente`, `clinidata_sbe.dtcartao`, `clinidata_sbe.tbarubver`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

One Measurement per `clinidata.dtresultado` row - one analyte result.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `clinidata_sbe.dtresultado.vrubrica` |  |
| `measurement_id` | `clinidata_sbe.dtresultado.navn` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `clinidata_sbe.dtanalextra.datarealizacao` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `clinidata_sbe.dtresultado.resultado` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `measurement_datetime` | `clinidata_sbe.dtanalextra.datarealizacao` |  |
| `measurement_source_value` | `clinidata_sbe.dtresultado.vrubrica` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` | `clinidata_sbe.dtresultado.resultado` |  |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `clinidata_new_dtw_test_result_to_measurement`

**Reads:** `clinidata.dtw_test_result`, `clinidata.dtw_exam_result`, `clinidata.dtw_episode_exam`, `clinidata.dtw_episode`, `clinidata.dtw_patient_institution`, `clinidata.dtv_ext_patient_episode`, `clinidata.tbw_ext_patient_episode_type`, `clinidata.tbw_ex_version_comp`, `clinidata.tbw_ex_unit`, `clinidata.dtw_test_result_micro`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

Map native MaxData lab results (``dtw_test_result`` and its join graph) to OMOP MEASUREMENT, for sites that carry no ``clinidatares``/``clinidatares_2`` convenience view over that schema.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `clinidata.dtw_test_result.id` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `clinidata.dtw_episode_exam.collection_date` |  |
| `measurement_date` | `clinidata.dtw_episode_exam.processing_start_date` |  |
| `measurement_date` | `clinidata.dtw_episode.start_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode_exam.collection_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode_exam.processing_start_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode.start_date` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` | `clinidata.dtw_test_result.normal_value` |  |
| `value_as_number` | `clinidata.dtw_test_result.normal_value` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `measurement_source_value` | `clinidata.dtw_test_result.ex_test_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` | `clinidata.tbw_ex_unit.name` |  |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` | `clinidata.dtw_test_result.normal_value` |  |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `note_ecog_to_measurement`

**Reads:** `omop_cdm_ohdsi.note`

ECOG performance status score (0-4) mined from free-text clinical notes.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` |  | constant / default |
| `person_id` | `note.person_id` |  |
| `measurement_date` |  | constant / default |
| `measurement_type_concept_id` |  | constant / default |
| `value_as_number` |  | constant / default |
| `visit_occurrence_id` | `note.visit_occurrence_id` |  |
| `measurement_datetime` |  | constant / default |
| `measurement_source_value` |  | constant / default |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |

## Cleaning

- `del_measurements_with_no_person` — Delete Measurement rows that reference a non-existent person.
- `del_measurements_with_future_date` — Delete Measurement rows whose measurement date is in the future.
- `del_measurements_before_birth` — Delete Measurement rows dated before the person's birth.
