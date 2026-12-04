# DRUG_EXPOSURE

## `sgd_med_items_receita_to_drug_exposure`

**Reads:** `sgd.med_receitas`, `sgd.med_items_receita`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`, `aux.medicamento`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `drug_exposure_id` | `sgd.med_receitas.cod_receita` |  |
| `drug_exposure_id` | `sgd.med_items_receita.medicamento` |  |
| `drug_exposure_id` | `sgd.med_receitas.cod_modulo` |  |
| `person_id` | `person.person_id` |  |
| `drug_exposure_start_date` | `sgd.med_receitas.dta_prescricao` |  |
| `drug_exposure_end_date` | `sgd.med_receitas.dta_prescricao` |  |
| `drug_type_concept_id` |  | constant / default |
| `quantity` | `sgd.med_items_receita.linha_renovavel` |  |
| `quantity` | `aux.medicamento.quant_tot` |  |
| `quantity` | `sgd.med_items_receita.qt` |  |
| `quantity` | `sgd.med_receitas.num_copias` |  |
| `sig` | `sgd.med_items_receita.posologia` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `drug_exposure_start_datetime` | `sgd.med_receitas.dta_prescricao` |  |
| `drug_exposure_end_datetime` | `sgd.med_receitas.dta_prescricao` |  |
| `drug_source_value` | `aux.medicamento.atc` |  |
| `drug_source_value` | `aux.medicamento.med_id` |  |
| `drug_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `route_source_value` | `aux.medicamento.vias_admin_id` |  |
| `route_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `route_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_med_items_receita_to_drug_exposure`

**Reads:** `sinus.med_receitas`, `sinus.med_items_receita`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`, `aux.medicamento`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `drug_exposure_id` | `sinus.med_receitas.cod_receita` |  |
| `drug_exposure_id` | `sinus.med_items_receita.medicamento` |  |
| `person_id` | `person.person_id` |  |
| `drug_exposure_start_date` | `sinus.med_receitas.dta_prescricao` |  |
| `drug_exposure_end_date` | `sinus.med_receitas.dta_prescricao` |  |
| `drug_type_concept_id` |  | constant / default |
| `quantity` | `sinus.med_items_receita.linha_renovavel` |  |
| `quantity` | `aux.medicamento.quant_tot` |  |
| `quantity` | `sinus.med_items_receita.qt` |  |
| `quantity` | `sinus.med_receitas.num_copias` |  |
| `sig` | `sinus.med_items_receita.posologia` |  |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `drug_exposure_start_datetime` | `sinus.med_receitas.dta_prescricao` |  |
| `drug_exposure_end_datetime` | `sinus.med_receitas.dta_prescricao` |  |
| `drug_source_value` | `aux.medicamento.atc` |  |
| `drug_source_value` | `aux.medicamento.med_id` |  |
| `drug_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `route_source_value` | `aux.medicamento.vias_admin_id` |  |
| `route_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `route_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgicm_ph_prescricoes_to_drug_exposure`

**Reads:** `sgicm.ph_prescricoes`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `aux.chnm`

Drug identification: ph_med_pres.chnm (priority 1, when non-null/non-zero and it resolves via aux.chnm with a non-null atc) identifies the drug directly, as before. A line whose chnm doesn't resolve this way now falls back (priority 2) to ph_med_pres.medicamento -> sgicm.ph_medicamentos.medicamento, keyed the same way sgicm_ph_cito_preparacao_to_drug_exposure identifies cytotoxic drugs (medicamento + optional codigo_atc), instead of being dropped.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `drug_exposure_id` | `sgicm.ph_med_pres.linha` |  |
| `drug_exposure_id` | `sgicm.ph_med_pres.prescricao` |  |
| `drug_exposure_id` | `sgicm.ph_prescricoes.t_episodio` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `drug_exposure_start_date` |  | constant / default |
| `drug_exposure_end_date` |  | constant / default |
| `verbatim_end_date` |  | constant / default |
| `drug_type_concept_id` |  | constant / default |
| `quantity` |  | constant / default |
| `visit_occurrence_id` | `sgicm.ph_prescricoes.episodio` |  |
| `visit_occurrence_id` | `sgicm.ph_prescricoes.t_episodio` |  |
| `drug_exposure_start_datetime` |  | constant / default |
| `drug_exposure_end_datetime` |  | constant / default |
| `drug_source_value` |  | constant / default |
| `drug_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_source_concept_id` |  | 0 |
| `route_source_value` |  | constant / default |
| `route_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `route_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgicm_ph_prescricoes_amb_to_drug_exposure`

**Reads:** `sgicm.ph_prescricoes_amb`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `aux.chnm`

Maps ambulatory pharmacy prescription lines (sgicm.ph_prescricoes_amb + sgicm.ph_med_pres) to the OMOP Drug Exposure table. Each row in sgicm.ph_med_pres represents one drug line within an ambulatory prescription, covering oral targeted therapies (e.g. osimertinib, abemaciclib, abiraterona) dispensed via Farmácia Hospitalar Ambulatório.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `drug_exposure_id` | `sgicm.ph_med_pres.linha` |  |
| `drug_exposure_id` | `sgicm.ph_med_pres.prescricao` |  |
| `drug_exposure_id` | `amb_candidates.t_episodio` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `drug_exposure_start_date` |  | constant / default |
| `drug_exposure_end_date` |  | constant / default |
| `verbatim_end_date` |  | constant / default |
| `drug_type_concept_id` |  | constant / default |
| `quantity` |  | constant / default |
| `visit_occurrence_id` | `visit_occurrence.visit_occurrence_id` |  |
| `drug_exposure_start_datetime` |  | constant / default |
| `drug_exposure_end_datetime` |  | constant / default |
| `drug_source_value` |  | constant / default |
| `drug_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_source_concept_id` |  | 0 |
| `route_source_value` |  | constant / default |
| `route_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `route_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgicm_ph_cito_preparacao_to_drug_exposure`

**Reads:** `sgicm.ph_cito_preparacao`, `sgicm.ph_cito_protocolo_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`

Maps cytotoxic protocol administration sessions from the GlinTTHS cytotoxic module to the OMOP Drug Exposure table. Each row in sgicm.ph_cito_preparacao represents one administration session (one cycle-day visit to Hospital de Dia - Quimioterapia). Each drug prescribed for that session via sgicm.ph_cito_protocolo_pres produces one drug_exposure row.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `drug_exposure_id` | `sgicm.ph_cito_preparacao.id_prep` |  |
| `drug_exposure_id` | `sgicm.ph_cito_protocolo_pres.medicamento` |  |
| `drug_exposure_id` | `sgicm.ph_cito_preparacao.t_episodio` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `drug_exposure_start_date` | `sgicm.ph_cito_preparacao.data_adm` |  |
| `drug_exposure_end_date` | `sgicm.ph_cito_preparacao.data_adm` |  |
| `drug_type_concept_id` |  | constant / default |
| `quantity` | `sgicm.ph_cito_protocolo_pres.dose` |  |
| `sig` | `sgicm.ph_cito_preparacao.ciclo` |  |
| `sig` | `sgicm.ph_cito_preparacao.dia` |  |
| `visit_occurrence_id` | `sgicm.ph_cito_preparacao.episodio` |  |
| `visit_occurrence_id` | `sgicm.ph_cito_preparacao.t_episodio` |  |
| `dose_unit_source_value` | `sgicm.ph_cito_protocolo_pres.unidade` |  |
| `drug_exposure_start_datetime` | `sgicm.ph_cito_preparacao.data_adm` |  |
| `drug_exposure_end_datetime` | `sgicm.ph_cito_preparacao.data_adm` |  |
| `drug_source_value` | `sgicm.ph_cito_protocolo_pres.medicamento` |  |
| `drug_source_value` | `sgicm.ph_medicamentos.codigo_atc` |  |
| `drug_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drug_source_concept_id` |  | 0 |
| `route_source_value` | `sgicm.ph_cito_protocolo_pres.via_adm` |  |
| `route_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `route_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## Cleaning

- `del_drugs_with_no_person` — Delete DrugExposure rows that reference a non-existent person.
- `del_drugs_with_future_date` — Delete DrugExposure rows whose start or end date is in the future.
- `del_drugs_before_birth` — Delete DrugExposure rows starting before the person's birth.
