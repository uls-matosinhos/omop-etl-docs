# NOTE

## `sape_status_to_note`

**Reads:** `sape.status`, `sape.contactos`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `sape.status.id_status` |  |
| `person_id` | `person.person_id` |  |
| `note_date` | `sape.status.data` |  |
| `note_datetime` | `sape.status.data` |  |
| `note_datetime` | `sape.status.hora` |  |
| `note_type_concept_id` |  | constant / default |
| `note_text` | `sape.status.especificacao` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` |  | constant / default |
| `note_source_value` |  | constant / default |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_cli_diario_to_note`

**Reads:** `sgd.cli_diario`, `sgd.int_admissoes`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `sgd.cli_diario.num_diario` |  |
| `person_id` | `person.person_id` |  |
| `note_date` | `visit_occurrence.visit_start_date` |  |
| `note_date` | `visit_occurrence.visit_end_date` |  |
| `note_date` | `sgd.cli_diario.data` |  |
| `note_date` | `sgd.cli_diario.hora` |  |
| `note_type_concept_id` |  | constant / default |
| `note_title` |  | constant / default |
| `note_text` | `sgd.cli_diario.diario` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `note_datetime` | `visit_occurrence.visit_start_date` |  |
| `note_datetime` | `visit_occurrence.visit_end_date` |  |
| `note_datetime` | `sgd.cli_diario.data` |  |
| `note_datetime` | `sgd.cli_diario.hora` |  |
| `note_source_value` |  | constant / default |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_int_historia_clinica_to_note`

**Reads:** `sgd.int_historia_clinica`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `sgd.int_historia_clinica.int_episodio` |  |
| `person_id` | `person.person_id` |  |
| `note_date` | `visit_occurrence.visit_start_date` |  |
| `note_datetime` | `visit_occurrence.visit_start_datetime` |  |
| `note_type_concept_id` |  | constant / default |
| `note_title` |  | constant / default |
| `note_text` | `sgd.int_historia_clinica.historia` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `note_source_value` |  | constant / default |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_sys_outros_items_doc_to_note`

**Reads:** `sgd.sys_documentos`, `sgd.sys_outros_items_doc`, `sgd.sys_items_documento`, `sgd.sys_dominios`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `sgd.sys_outros_items_doc.numero` |  |
| `note_id` | `sgd.sys_documentos.cod_documento` |  |
| `person_id` | `person.person_id` |  |
| `note_date` | `visit_occurrence.visit_start_date` |  |
| `note_date` | `visit_occurrence.visit_end_date` |  |
| `note_date` | `sgd.sys_documentos.data_criacao` |  |
| `note_type_concept_id` |  | constant / default |
| `note_title` | `sgd.sys_items_documento.descricao` |  |
| `note_title` | `sgd.sys_outros_items_doc.tipo` |  |
| `note_text` | `sgd.sys_outros_items_doc.descricao` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `note_datetime` | `visit_occurrence.visit_start_date` |  |
| `note_datetime` | `visit_occurrence.visit_end_date` |  |
| `note_datetime` | `sgd.sys_documentos.data_criacao` |  |
| `note_source_value` | `sgd.sys_items_documento.cod_item` |  |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_sys_textos_to_note`

**Reads:** `sgd.sys_documentos`, `sgd.sys_textos`, `sgd.sys_items_documento`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `sgd.sys_textos.cod_item` |  |
| `note_id` | `sgd.sys_documentos.cod_documento` |  |
| `person_id` | `person.person_id` |  |
| `note_date` | `visit_occurrence.visit_start_date` |  |
| `note_date` | `visit_occurrence.visit_end_date` |  |
| `note_date` | `sgd.sys_documentos.data_criacao` |  |
| `note_type_concept_id` |  | constant / default |
| `note_title` | `sgd.sys_items_documento.descricao` |  |
| `note_text` | `sgd.sys_textos.texto` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `note_datetime` | `visit_occurrence.visit_start_date` |  |
| `note_datetime` | `visit_occurrence.visit_end_date` |  |
| `note_datetime` | `sgd.sys_documentos.data_criacao` |  |
| `note_source_value` | `sgd.sys_items_documento.cod_item` |  |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_med_soap_to_note`

**Reads:** `sinus.med_soap`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `note_id` | `%(135901066960272 anon)s.note_id` |  |
| `person_id` | `%(135901066960272 anon)s.person_id` |  |
| `note_date` | `%(135901066960272 anon)s.dta_registo` |  |
| `note_type_concept_id` |  | constant / default |
| `note_text` | `%(135901066960272 anon)s.texto` |  |
| `encoding_concept_id` |  | constant / default |
| `language_concept_id` |  | constant / default |
| `visit_occurrence_id` | `%(135901066960272 anon)s.visit_occurrence_id` |  |
| `note_datetime` | `%(135901066960272 anon)s.dta_registo` |  |
| `note_source_value` | `%(135901066960272 anon)s.col` |  |
| `note_class_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `note_class_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.note_class_concept_id, source_to_concept_map_1.source_concept_id, 0) |

## Cleaning

- `del_notes_with_no_person` — Delete Note rows that reference a non-existent person.
- `del_notes_with_future_date` — Delete Note rows whose note date is in the future.
- `del_notes_before_birth` — Delete Note rows dated before the person's birth.
