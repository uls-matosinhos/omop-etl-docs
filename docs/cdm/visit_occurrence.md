# VISIT_OCCURRENCE

## `sgd_blo_registo_to_visit_occurrence`

**Reads:** `sgd.blo_registo`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` | `sgd.blo_registo.blo_num_reg` |  |
| `person_id` | `person.person_id` |  |
| `visit_start_date` | `sgd.blo_registo.dta_intervencao` |  |
| `visit_end_date` | `sgd.blo_registo.dta_intervencao` |  |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` | `sgd.blo_registo.dta_intervencao` |  |
| `visit_end_datetime` | `sgd.blo_registo.dta_intervencao` |  |
| `visit_source_value` | `sgd.blo_registo.cod_espec_req` |  |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` | `sgd.blo_registo.cod_proveniencia` |  |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` | `sgd.blo_registo.cod_destino` |  |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_con_registadas_to_visit_occurrence`

**Reads:** `sgd.con_registadas`, `sgd.con_registadas_altas`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

Maps data from SGD ConRegistadas, ConRegistadasAltas, IdeHospitalar, SysNovasEspecialidades, SysProveniencias, and SysDestinos to the OMOP VISIT_OCCURRENCE table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` |  | constant / default |
| `person_id` | `person.person_id` |  |
| `visit_start_date` |  | constant / default |
| `visit_end_date` |  | constant / default |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` |  | constant / default |
| `visit_end_datetime` |  | constant / default |
| `visit_source_value` |  | constant / default |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` |  | constant / default |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_hdi_sessoes_to_visit_occurrence`

**Reads:** `sgd.hdi_sessoes`, `sgd.hdi_admissoes`, `sgd.hdi_altas`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

Transforms and maps data from SGD HdiSessoes, HdiAdmissoes, HdiAltas, IdeHospitalar, SysNovasEspecialidades, SysProveniencias, and SysDestinos to the OMOP VISIT_OCCURRENCE table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` |  | constant / default |
| `person_id` | `person.person_id` |  |
| `visit_start_date` |  | constant / default |
| `visit_end_date` |  | constant / default |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` |  | constant / default |
| `visit_end_datetime` |  | constant / default |
| `visit_source_value` |  | constant / default |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` |  | constant / default |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_ide_rad_episodios_to_visit_occurrence`

**Reads:** `sgd.ide_rad_episodios`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

Maps STANDALONE radiology episodes from SGD IdeRadEpisodios to VISIT_OCCURRENCE.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` | `sgd.ide_rad_episodios.num_episodio` |  |
| `person_id` | `person.person_id` |  |
| `visit_start_date` | `sgd.ide_rad_episodios.dta_episodio` |  |
| `visit_end_date` | `sgd.ide_rad_episodios.dta_episodio` |  |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` | `sgd.ide_rad_episodios.dta_episodio` |  |
| `visit_end_datetime` | `sgd.ide_rad_episodios.dta_episodio` |  |
| `visit_source_value` | `sgd.ide_rad_episodios.cod_especialidade` |  |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` | `sgd.ide_rad_episodios.cod_proveniencia` |  |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_int_altas_hospital_to_visit_occurrence`

**Reads:** `sgd.int_admissoes`, `sgd.int_altas_hospital`, `sgd.ide_hospitalar`, `sgd.int_transferencias`, `omop_cdm_ohdsi.person`

Maps data from SGD IntAdmissoes, IntAltasHospital, and IdeHospitalar to the OMOP VISIT_OCCURRENCE table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` | `sgd.int_admissoes.int_episodio` |  |
| `person_id` | `person.person_id` |  |
| `visit_start_date` | `sgd.int_admissoes.dta_internamento` |  |
| `visit_end_date` | `sgd.int_admissoes.dta_internamento` |  |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` | `sgd.int_admissoes.dta_internamento` |  |
| `visit_end_datetime` | `sgd.int_admissoes.dta_internamento` |  |
| `visit_source_value` | `sgd.int_transferencias.cod_especialidade` |  |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` | `sgd.int_admissoes.cod_proveniencia` |  |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_urg_altas_to_visit_occurrence`

**Reads:** `sgd.urg_admissoes`, `sgd.urg_altas`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

Transforms and maps data from SGD UrgAdmissoes, UrgAltas, IdeHospitalar, SysNovasEspecialidades, SysProveniencias, and SysDestinos to the OMOP VISIT_OCCURRENCE table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` | `sgd.urg_admissoes.urg_episodio` |  |
| `person_id` | `person.person_id` |  |
| `visit_start_date` | `sgd.urg_admissoes.dta_admissao` |  |
| `visit_end_date` | `sgd.urg_admissoes.dta_admissao` |  |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` | `sgd.urg_admissoes.dta_admissao` |  |
| `visit_end_datetime` | `sgd.urg_admissoes.dta_admissao` |  |
| `visit_source_value` |  | constant / default |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` | `sgd.urg_admissoes.cod_proveniencia` |  |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_sam_consultas_to_visit_occurrence`

**Reads:** `sinus.sam_consultas`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `visit_occurrence_id` | `sinus.sam_consultas.num_episodio` |  |
| `person_id` | `person.person_id` |  |
| `visit_start_date` | `sinus.sam_consultas.dta_visto` |  |
| `visit_start_date` | `sinus.sam_consultas.data` |  |
| `visit_end_date` | `sinus.sam_consultas.dta_visto` |  |
| `visit_end_date` | `sinus.sam_consultas.data` |  |
| `visit_end_date` | `sinus.sam_consultas.dta_fim` |  |
| `visit_type_concept_id` |  | constant / default |
| `visit_start_datetime` | `sinus.sam_consultas.dta_visto` |  |
| `visit_start_datetime` | `sinus.sam_consultas.data` |  |
| `visit_end_datetime` | `sinus.sam_consultas.dta_visto` |  |
| `visit_end_datetime` | `sinus.sam_consultas.data` |  |
| `visit_end_datetime` | `sinus.sam_consultas.dta_fim` |  |
| `visit_source_value` | `sinus.sam_consultas.tipo_cons` |  |
| `visit_source_value` | `sinus.sam_consultas.modo_realizacao` |  |
| `visit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.visit_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `visit_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `admitted_from_source_value` |  | constant / default |
| `admitted_from_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `admitted_from_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_source_value` |  | constant / default |
| `discharged_to_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `discharged_to_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## Cleaning

- `del_visits_with_no_person` — Delete VisitOccurrence rows that reference a non-existent person.
- `del_visits_with_future_date` — Delete VisitOccurrence rows whose start or end date is in the future.
