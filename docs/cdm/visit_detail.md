# VISIT_DETAIL

## `sgd_int_transferencias_to_visit_detail`

**Reads:** `sgd.int_admissoes`, `sgd.int_altas_hospital`, `sgd.ide_hospitalar`, `sgd.int_transferencias`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.person`

Maps data from SGD IntTransferencias to the OMOP VISIT_DETAIL table.

Each transfer record (IntTransferencias) within an inpatient episode produces one visit detail row, capturing the ward/specialty segment of the stay. The parent VISIT_OCCURRENCE_ID is derived from the episode (int_episodio) and links back to the record produced by sgd_int_altas_hospital_to_visit_occurrence.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_detail_id` | `sgd.int_transferencias.num_transferencia` |  |
| `person_id` | `person.person_id` |  |
| `visit_detail_start_date` | `sgd.int_transferencias.dta_entrada` |  |
| `visit_detail_end_date` | `sgd.int_transferencias.dta_entrada` |  |
| `visit_detail_end_date` | `sgd.int_transferencias.dta_saida` |  |
| `visit_detail_type_concept_id` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `visit_detail_start_datetime` | `sgd.int_transferencias.dta_entrada` |  |
| `visit_detail_end_datetime` | `sgd.int_transferencias.dta_entrada` |  |
| `visit_detail_end_datetime` | `sgd.int_transferencias.dta_saida` |  |
| `visit_detail_source_value` | `sgd.int_transferencias.cod_especialidade` |  |
| `visit_detail_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_detail_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_detail_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_detail_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_detail_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` | `sgd.int_transferencias.cod_especialidade_prev` |  |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## Cleaning

- `del_visit_details_with_no_person` — Delete VisitDetail rows that reference a non-existent person.
- `del_visit_details_with_no_visit` — Delete VisitDetail rows whose parent VISIT_OCCURRENCE is missing.
- `del_visit_details_before_birth` — Delete VisitDetail rows starting before the person's birth.
