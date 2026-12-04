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

Drug identification: ph_med_pres.chnm (priority 1, when non-null/non-zero and it
resolves via aux.chnm with a non-null atc) identifies the drug directly, as before.
A line whose chnm doesn't resolve this way now falls back (priority 2) to
ph_med_pres.medicamento -> sgicm.ph_medicamentos.medicamento, keyed the same way
sgicm_ph_cito_preparacao_to_drug_exposure identifies cytotoxic drugs (medicamento +
optional codigo_atc), instead of being dropped.

NOTE: lines whose medicamento starts with PROTOCOL_MEDICAMENTO_PREFIX ("0900") are now
EXCLUDED here (regimen level -> EPISODE, sgicm_ph_prescricoes_to_episode); the fallback below
serves the other chnm-less codes. The exclusion is applied as a POST-filter over an already
row_number()-ed CTE (`numbered` -> `resolved`), not inside the join that computes
drug_exposure_id -- doing the latter would number the POST-exclusion rowset and shift the id
of every surviving line after a 0900 line in the same prescricao versus upstream/main. The
rest of this note is the original #51 rationale.

This fallback exists because ph_med_pres.medicamento carries two categories of code:
individual drug SKUs (chnm-resolvable) and protocol/combination regimen codes prefixed
`0900...` (e.g. "PULMAO AMIVANTAMAB + QT (CARBO+PEM) C1 <80kg"), which bundle multiple
drugs and have NO chnm value at all. Requiring chnm silently excluded every one of
these -- real production volume, hundreds of administrations for several individual
codes -- before they ever reached drug_source_value/STC. See issue #51.

Both candidate paths are built as a UNION ALL, ranked by priority per ph_med_pres row
(r.prescricao, r.linha), keeping only the top-ranked match per row -- mirrors the
amb_candidates/amb_resolved pattern in sgicm_ph_prescricoes_amb.py. A row matching
neither path produces no candidate in either branch and is excluded, same as before
this fallback was added.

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

Maps ambulatory pharmacy prescription lines (sgicm.ph_prescricoes_amb + sgicm.ph_med_pres)
to the OMOP Drug Exposure table. Each row in sgicm.ph_med_pres represents one drug line
within an ambulatory prescription, covering oral targeted therapies (e.g. osimertinib,
abemaciclib, abiraterona) dispensed via Farmácia Hospitalar Ambulatório.

### Transformation Logic

Drug identification: sgicm.ph_med_pres.chnm is empty for 100% of ambulatory lines in
production (confirmed 2026-08-21 via diagnostic query, see DISCUSSION NOTES below), so
drug identity is instead resolved via sgicm.ph_med_pres.medicamento -> sgicm.ph_medicamentos
(matched on medicamento, unique: confirmed 2026-08-24, 37256 rows / 37256 distinct
medicamento in production) -> sgicm.ph_medicamentos.chnm -> aux.chnm.chnm_id. This bridge
recovers ~97.7% of joined rows in production, vs. ~70% via ph_medicamentos.codigo_atc
directly, so chnm (not codigo_atc) is the join key onward to aux.chnm and the existing
ATC/route resolution via aux.chnm is unchanged. From aux.chnm, atc resolves to a standard
OMOP concept via the Source-to-Concept Map; route of administration is similarly mapped.

aux.chnm.chnm_id is NOT unique (confirmed 2026-08-24: 2673 rows / 2508 distinct chnm_id
in production -- multiple medicamento codes, e.g. different pack sizes of the same drug,
legitimately share one chnm; aux.chnm is built grouped by medicamento, not by chnm, see
sgicm_ph_medicamentos_to_aux_chnm). aux_chnm_to_concept already accounts for this by
grouping aux.chnm by chnm_id before building Concept rows; this job dedups the same way
via a chnm_id-grouped CTE before joining, so the chnm join can't fan out into duplicate
drug_exposure rows for a single prescription line. A first production run without this
dedup (2026-08-24) inserted 1,276,733 rows against a 418,711-row source table and
triggered the framework's row-count consistency warning; the ph_med_pres line-level
fan-out (~3.4 med_pres lines per prescricao, see query 4) explains most but likely not
all of that gap, with this chnm_id fan-out as a probable contributor.

### Source -> Target Mapping

| CDM Field                | Source                                             | Notes |
| :----------------------- | :------------------------------------------------- | :---- |
| drug_exposure_id         | sgicm.ph_med_pres.prescricao, sgicm.ph_med_pres.linha | Synthetic key: KS + id_modulo + prescricao x 100 + linha. The slot WIDTH of 100 is unjustified by the declared types and is blocked on site maxima -- see the keyspace note at the id expression (sclinico-to-omop#145). |
| person_id                | cdm.visit_occurrence.person_id                     | Resolved via visit outer join -- still dropped by the framework's automatic NOT NULL guard on person_id if unmatched (see Inclusion Criteria) |
| drug_exposure_start_date | sgicm.ph_prescricoes_amb.data_presc                | Prescription date -- sourced from amb, not from the ph_med_pres line, per 2026-08-21 discussion with Tiago |
| drug_exposure_end_date   | sgicm.ph_med_pres.dt_fim (falls back to amb.data_presc) | Clamped: >= start_date and <= current date |
| verbatim_end_date        | sgicm.ph_med_pres.dt_fim                           | Raw end date before clamping |
| quantity                 | sgicm.ph_med_pres.qt_total                         | Total units prescribed for the line |
| drug_type_concept_id     | 32838                                              | EHR prescription |
| drug_source_value        | aux.chnm.atc, aux.chnm.chnm_id (falls back to sgicm.ph_medicamentos.codigo_atc, .medicamento) | SgicmDrugSemanticKey(atc, chnm) when chnm resolves, else SgicmCitoDrugSemanticKey(atc, medicamento) -> STC lookup key. chnm_id reached via ph_med_pres.medicamento -> ph_medicamentos.chnm, not ph_med_pres.chnm (see Transformation Logic). Fallback covers protocol/combination regimen codes with no chnm at all (issue #51) |
| route_source_value       | aux.chnm.vias_admin_id (falls back to sgicm.ph_med_pres.via_adm) | InfarmedRouteSemanticKey(via) when chnm resolves, else SgicmCitoRouteSemanticKey(via) -> STC lookup key |
| visit_occurrence_id      | sgicm.ph_prescricoes_amb.t_episodio + episodio     | Synthetic: KS.ORGANIZATION + id_modulo + episodio |

### ID Generation (Synthetic Keys)

drug_exposure_id = KS.ORGANIZATION + KS.DRUG_EXPOSURE.SGICM_PH_PRESCRICOES_AMB + id_modulo + prescricao x 100 + ph_med_pres.linha

visit_occurrence_id = KS.ORGANIZATION + id_modulo + episodio (cast to Integer)

id_modulo is derived from sgicm.ph_prescricoes_amb.t_episodio via COD_MODULO.KS_MAP. Matched
against both COD_MODULO's short codes (CON/HDI/INT/URG/BLO/RAD, the dominant production
format) and T_EPISODIO's legacy full Portuguese words (a residual ~147-row minority, at
least for HDI) -- see DISCUSSION NOTES for the production breakdown. t_episodio="MED" has
no COD_MODULO bucket of its own anywhere upstream (confirmed with the team on 2026-08-21)
and is mapped onto COD_MODULO.CON (Consultas) rather than minting a new keyspace slot.

### Inclusion Criteria & Assumptions

* **Prescription linkage via two id spaces:** sgicm.ph_med_pres.prescricao is matched against sgicm.ph_prescricoes_amb.prescricao directly, OR (with lower priority) against ph_prescricoes_amb.prescricao_hdia, which links a Hospital de Dia infusion administration back to its ambulatory prescription under a separate id space (confirmed 2026-08-25). A direct .prescricao match always wins if both would match, so the two id spaces colliding on the same value can't produce duplicate drug_exposure rows.
* **suspensa is not used as a filter:** sgicm.ph_prescricoes_amb.suspensa is NULL for 100% of rows per production column profiling (see sgicm_schemas/etc/rules/sgicm.ph_prescricoes_amb.yaml) -- any suspensa-based exclusion is a no-op, so none is applied here.
* **Date required:** sgicm.ph_prescricoes_amb.data_presc must be non-null and within [REF_START_DATE, current date]. Previously this was ph_med_pres.dt_inicio -- switched to amb's own date per the hypothesis that dt_inicio is null/out-of-range specifically for ambulatory lines.
* **Protocol codes excluded:** lines whose medicamento starts with PROTOCOL_MEDICAMENTO_PREFIX ("0900") are EXCLUDED (regimen level -> EPISODE, sgicm_ph_prescricoes_amb_to_episode); the #51 fallback below now serves only the other chnm-less codes. The exclusion is applied as a POST-filter over an already row_number()-ed CTE (`numbered` -> `resolved`), not inside the join that computes drug_exposure_id -- doing the latter would number the POST-exclusion rowset and shift the id of every surviving line after a 0900 line in the same prescricao versus upstream/main.
* **Drug identification required, chnm optional:** sgicm.ph_med_pres.medicamento must match sgicm.ph_medicamentos.medicamento -- still an inner join, so a line whose medicamento can't be resolved this way is excluded. The aux.chnm bridge (med.chnm -> aux.chnm.chnm_id) is now an OUTER join, not inner (see issue #51): protocol/combination regimen codes (medicamento prefixed `0900...`, e.g. "PULMAO AMIVANTAMAB + QT (CARBO+PEM) C1 <80kg") have NULL chnm entirely -- ph_medicamentos.chnm identifies a single drug SKU, and these codes represent a bundled multi-drug regimen, not one. Requiring chnm silently excluded all such lines (hundreds of administrations per code in production, per issue #51's diagnostics) before they ever reached drug_source_value/STC. A line whose chnm doesn't resolve now falls back to the same medicamento+codigo_atc identification pattern already used by sgicm_ph_cito_preparacao_to_drug_exposure (SgicmCitoDrugSemanticKey / SgicmCitoRouteSemanticKey, keyed on the raw medicamento code and ph_med_pres.via_adm respectively), so the row still lands in drug_exposure and becomes visible to render-stc for curation, instead of being silently dropped. The aux.chnm join no longer requires atc to be non-null -- aux.chnm itself is built via an outer join to AtcLnk (see sgicm_ph_medicamentos_to_aux_chnm), so atc-less chnm rows are a legitimate, populated case, not a data gap.
* **Visit optional:** the join to cdm.VisitOccurrence is now a LEFT OUTER JOIN, not inner -- ambulatory dispensing may not correspond to any tracked visit. NOTE: this does not by itself change the row count, since person_id (sourced only from v.person_id) is non-nullable on DrugExposure and the OmopJob framework automatically appends `WHERE person_id IS NOT NULL` for any such column -- rows with no visit match still get dropped at that guard. The outer join only matters if/when person_id can be resolved through a path other than v; flagged for discussion, not yet resolved.
* **End date clamping:** If dt_fim < data_presc, end date is set to data_presc. If dt_fim > current date, end date is clamped to current date.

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

Maps cytotoxic protocol administration sessions from the GlinTTHS cytotoxic module to the
OMOP Drug Exposure table. Each row in sgicm.ph_cito_preparacao represents one administration
session (one cycle-day visit to Hospital de Dia - Quimioterapia). Each drug prescribed for
that session via sgicm.ph_cito_protocolo_pres produces one drug_exposure row.

### Transformation Logic

ph_cito_preparacao is the anchor — it is the unambiguous record of a patient attending
for a specific administration on a specific date. ph_cito_protocolo_pres provides the
drug lines prescribed for that protocol session (one row per drug per protocol day).
Drug identification uses ph_medicamentos.medicamento (the true identity, confirmed
unique: 37256 rows / 37256 distinct medicamento in production), enriched with
codigo_atc when available; cytotoxic drugs are not in the CHNM catalog. Visit is
linked via ph_cito_preparacao.t_episodio and episodio.

codigo_atc is NOT required (confirmed 2026-08-25, same root cause class as issue #40):
several IV oncology drugs given via Hospital de Dia have real administration volume in
ph_cito_protocolo_pres but NULL codigo_atc in ph_medicamentos -- e.g. Amivantamab (154
lines, 19 passing all other filters), Ipilimumab (169 lines / 59 passing), Trastuzumab
Deruxtecan (861 / 231), Gemcitabina (7702 / 2519 combined), Topotecan (417 / 179),
Lurbinectedina (24 / 5). Requiring codigo_atc silently excluded all of them. codigo_atc
is coalesced to "" in the semantic key rather than dropped outright -- leaving it NULL
would collapse drug_source_value to NULL entirely (SQL string concatenation propagates
NULL through the whole key, not just the ATC segment), breaking the STC lookup for
every drug, not just the ATC-less ones.

### Source -> Target Mapping

| CDM Field                | Source                                                                        | Notes |
| :----------------------- | :---------------------------------------------------------------------------- | :---- |
| drug_exposure_id         | sgicm.ph_cito_preparacao.id_prep + row within session                         | Synthetic: KS.ORGANIZATION + KS.DRUG_EXPOSURE.SGICM_PH_CITO_PREPARACAO + id_modulo + id_prep * 100 + row_number |
| person_id                | cdm.visit_occurrence.person_id                                                | Resolved via visit join |
| drug_exposure_start_date | sgicm.ph_cito_preparacao.data_adm                                             | Administration date |
| drug_exposure_end_date   | sgicm.ph_cito_preparacao.data_adm                                             | Same as start — single-day IV administration |
| verbatim_end_date        | NULL                                                                          | Not applicable for single-day administration |
| drug_type_concept_id     | 32825                                                                         | EHR dispensing record |
| quantity                 | sgicm.ph_cito_protocolo_pres.dose                                             | Prescribed dose for this session |
| dose_unit_source_value   | sgicm.ph_cito_protocolo_pres.unidade                                          | Unit of the prescribed dose (e.g. MG, MG/M2) |
| route_source_value       | sgicm.ph_cito_protocolo_pres.via_adm                                          | SgicmCitoRouteSemanticKey(via) -> STC lookup key |
| drug_source_value        | sgicm.ph_medicamentos.codigo_atc + sgicm.ph_cito_protocolo_pres.medicamento   | SgicmCitoDrugSemanticKey(atc, medicamento) -> STC lookup key |
| sig                      | sgicm.ph_cito_preparacao.ciclo + dia                                          | Formatted as "Cycle N D1" |
| visit_occurrence_id      | sgicm.ph_cito_preparacao.t_episodio + episodio                                | Synthetic: KS.ORGANIZATION + id_modulo + episodio |

### ID Generation (Synthetic Keys)

drug_exposure_id = KS.ORGANIZATION + KS.DRUG_EXPOSURE.SGICM_PH_CITO_PREPARACAO + id_modulo + id_prep * 100 + row_number

row_number is partitioned by id_prep and ordered by medicamento, giving each drug line
within a session a unique offset (supports up to 99 drugs per session).

visit_occurrence_id = KS.ORGANIZATION + id_modulo + episodio (cast to Integer)

id_modulo is derived from sgicm.ph_cito_preparacao.t_episodio via COD_MODULO.KS_MAP.

### Inclusion Criteria & Assumptions

* **Administration date required:** sgicm.ph_cito_preparacao.data_adm must fall within [REF_START_DATE, current date].
* **Numeric episodio required:** sgicm.ph_cito_preparacao.episodio must match ^[0-9]+$ — non-numeric values are excluded.
* **ATC code optional:** sgicm.ph_medicamentos.codigo_atc is no longer required (2026-08-25 fix) -- medicamento alone is the drug identity, codigo_atc is enrichment coalesced to "" when absent. A drug with no ATC still produces a drug_exposure row, just with drug_concept_id falling back to the framework default (0) unless render-stc/manual curation adds an STC entry keyed on the ATC-less code.
* **Visit required:** episodio must match a visit_occurrence_id in the CDM. Rows with no matching visit are silently excluded.
* **Status filter pending:** citp.flag_estado filter not yet applied — valid state values must be confirmed (see issue #4).
* **Protocol versioning pending:** ph_cito_protocolo_pres.versao and id_act semantics unconfirmed — filtering to active version may be required (see issue #4).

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
