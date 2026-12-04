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

This function focuses on medical consultations (ConRegistadas, ConRegistadasAltas), integrating data with hospital identifiers (IdeHospitalar), and maps it to the VISIT_OCCURRENCE table, focusing on medical consultations periods that are attributed to a specific specialty.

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

This function processes Day Hospital sessions (HdiSessoes, HdiAdmissoes, HdiAltas), hospital identifiers (IdeHospitalar), and additional details from SysNovasEspecialidades, SysProveniencias, and SysDestinos. It maps these to the VISIT_OCCURRENCE table, focusing on outpatient visits occurring in the context of Day Hospital.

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

ONLY `cod_modulo = 'RAD'` rows become visits. Everything else in this table is
a radiology act performed INSIDE another episode, and emitting it as a visit
is what broke the CDM's primary key.

`IdeRadEpisodios` declares no key of its own - a row is identified by (patient,
parent episode, parent module). The previous spelling took the module and the
episode number straight off the row:

    id_modulo = build_mapping(b.cod_modulo, COD_MODULO.KS_MAP)
    visit_occurrence_id = ORGANIZATION + id_modulo + b.num_episodio

For a row whose `cod_modulo` is URG/CON/INT/HDI/BLO that reconstructs THE
PARENT VISIT'S id exactly, and writes a second, different visit under it. The
keyspace itself is sound - module slots are 1e10 apart and the largest
`num_episodio` is ~9.9e7, so nothing overflows - it was simply being addressed
with another module's slot.

Measured at ULSEDV 2026-07-28. This job alone was smeared across six module
slots (1,2,3,4,5,7) and accounted for 5,575,624 of the 5,575,625 ids shared by
two jobs - every collision in the CDM but one:

    con x rad 2,481,172 | rad x urg 2,312,489 | hdi x rad 556,696
    rad x int   223,090 | blo x rad     2,177

Downstream that made `cost` unattributable: `cost_event_id` is a
`visit_occurrence_id`, so a price named ~7 admissions at once and the study's
index-admission cost was drawn arbitrarily (see ulsedv-mrn-lvl-planner#34).

NOT MODELLED AS `visit_detail` - and this is a deliberate stop, not an
oversight. The parent link is the one thing this table computes correctly, so
a `visit_detail` row is tempting. But `visit_detail` needs its OWN unique key
and the source cannot supply one: `num_aviso` is 108,039 distinct across 5.9M
rows with 5.8M NULLs, and the fullest natural key (num_sequencial,
num_episodio, cod_modulo, dta_episodio, cod_especialidade) still resolves only
5,899,565 of 5,925,951 rows - ~26,000 are indistinguishable on every column
that matters. Minting a surrogate would invent an identity the source does not
have. Tracked as a follow-up; the non-RAD acts remain reachable in
`sgd.ide_rad_episodios`.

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

This function integrates inpatient admissions and discharges data (IntAdmissoes, IntAltasHospital) and hospital identifiers (IdeHospitalar). It maps these to the VISIT_OCCURRENCE table, focusing on inpatient visits. Each episode (int_episodio) produces exactly one visit occurrence record. The specialty is taken from the first transfer of the episode (lowest num_transferencia).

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

This function integrates urgent care admission and discharge data (UrgAdmissoes, UrgAltas), hospital identifiers (IdeHospitalar), and additional details from SysNovasEspecialidades, SysProveniencias, and SysDestinos. It maps these to the VISIT_OCCURRENCE table, focusing on urgent care visits.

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
