# COST

## `sgd_urg_altas_to_cost`

**Reads:** `sgd.urg_admissoes`, `sgd.urg_altas`, `acss.acss_tariff`

Price one emergency-room episode from the ACSS tariff line in force on the
admission date. Emits one `cost` row per episode.

Joins:
  - `ad` -> `al` on `urg_episodio` (admission + discharge of the same episode);
  - `(ad, al)` -> `t` on `line_type = 'emergency'` and
    `subtype = cast(al.cod_tipo_urgencia, String)` (the urgency type - the
    ACSS emergency tariff is set per service type, e.g. polivalente /
    medico-cirurgica / basica), with the Portaria's
    `[effective_from, effective_to)` covering `ad.dta_admissao`.

  total_cost = t.amount

Subtype convention (see issue #7): the emergency tariff `subtype` is the
string form of `UrgAltas.cod_tipo_urgencia`. The tariff seeds for emergency
are not yet transcribed, so in production this job emits zero rows until
`acss_tariff.yaml` is populated with `line_type='emergency'` rows under that
convention; the logic is unit-tested against mock tariff rows.

Provenance: `cost_type_concept_id` = `PROVENANCE.TYPE_CONCEPT_ID` (the tariff
tier; the `tariff` label is not storable on CDM 5.4 `Cost`). Currency: EUR.
No DRG (`drg_source_value` left null - emergency is not GDH-grouped).

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `sgd.urg_admissoes.urg_episodio` | 1000003400000000000 + urg_admissoes_1.urg_episodio |
| `cost_event_id` | `sgd.urg_admissoes.urg_episodio` | 1000000010000000000 + urg_admissoes_1.urg_episodio |
| `cost_domain_id` |  | 'Visit' |
| `cost_type_concept_id` |  | 32838 |
| `currency_concept_id` |  | 44818568 |
| `total_cost` | `acss.acss_tariff.amount` |  |

## `sgd_con_registadas_to_cost`

**Reads:** `sgd.con_registadas`, `acss.acss_tariff`

Price one outpatient consultation from the ACSS tariff line in force on the
consultation date. Emits one `cost` row per registered consultation.

Joins:
  - `c` -> `t` on `line_type = 'consultation'` and `subtype = c.tip_consulta`
    (primeira / subsequente), with the Portaria's
    `[effective_from, effective_to)` covering `c.dta_realizacao`.

  total_cost = t.amount

Subtype convention (see issue #7): the consultation tariff `subtype` is
`ConRegistadas.tip_consulta` (the first-vs-subsequent code). The tariff seeds
for consultation are not yet transcribed, so in production this job emits zero
rows until `acss_tariff.yaml` is populated with `line_type='consultation'`
rows under that convention; the logic is unit-tested against mock tariff rows.

Only realised consultations are costed (`dta_realizacao` non-null) - scheduled
but unrealised rows are skipped.

Provenance: `cost_type_concept_id` = `PROVENANCE.TYPE_CONCEPT_ID` (tariff
tier). Currency: EUR. No DRG.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `sgd.con_registadas.con_episodio` | 1000003500000000000 + con_registadas_1.con_episodio |
| `cost_event_id` | `sgd.con_registadas.con_episodio` | 1000000020000000000 + con_registadas_1.con_episodio |
| `cost_domain_id` |  | 'Visit' |
| `cost_type_concept_id` |  | 32838 |
| `currency_concept_id` |  | 44818568 |
| `total_cost` | `acss.acss_tariff.amount` |  |

## `sgd_int_altas_hospital_to_cost`

**Reads:** `acss.gdh_episode`, `acss.acss_gdh_weight`, `acss.acss_base_price`

Price one inpatient `gdh_episode` under the Portaria in force on its
discharge date. Emits one `cost` row per episode.

Joins:
  - `e` -> `w` on (drg_system, gdh_code, severity, setting='INT') with the
    Portaria's `[effective_from, effective_to)` covering `dta_alta`;
  - `w` -> `b` on `portaria_ref` (one base price per Portaria - NATIONAL
    financing group for post-2017 Portarias).

Formula (matches the published Portaria 254/2018 in-range row):
  total_cost = relative_weight * base_price
             + max(0, los_days - outlier_upper_days) * diaria_eur

This is the high-outlier ("limiar superior") per-diem rule; in-range
episodes price exactly at weight * base. The short-stay ("limiar inferior")
and extreme-outlier ("limiar maximo") cases are not yet modelled - they
surface in the cost row as `cost_source_value = 'gdh:short_stay'` /
`'gdh:extreme_outlier'` (the type concept stays `gdh`) so downstream studies
can stratify and re-price if needed.

Provenance: `cost_type_concept_id` = `PROVENANCE.TYPE_CONCEPT_ID`, the
`cost_source_value` carries the tier label plus the portaria_ref so the
Portaria version is recoverable per row.

Currency: EUR (`currency_concept_id = 44818568`).

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `acss.gdh_episode.gdh_episode_id` |  |
| `cost_event_id` | `acss.gdh_episode.visit_occurrence_id` |  |
| `cost_domain_id` |  | constant / default |
| `cost_type_concept_id` |  | constant / default |
| `currency_concept_id` |  | constant / default |
| `total_cost` | `acss.acss_gdh_weight.relative_weight` |  |
| `total_cost` | `acss.acss_base_price.base_price` |  |
| `total_cost` | `acss.acss_gdh_weight.diaria_eur` |  |
| `total_cost` | `acss.gdh_episode.los_days` |  |
| `total_cost` | `acss.acss_gdh_weight.outlier_upper_days` |  |
| `drg_source_value` | `acss.gdh_episode.gdh_code` |  |
| `drg_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drg_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_hdi_altas_to_cost`

**Reads:** `acss.gdh_episode`, `acss.acss_gdh_weight`, `acss.acss_base_price`

Price one ambulatory-surgery `gdh_episode` under the Portaria in force on its
date. Emits one `cost` row per episode.

Joins:
  - `e` -> `w` on (drg_system, gdh_code, severity, setting='AMB') with the
    Portaria's `[effective_from, effective_to)` covering `dta_alta`;
  - `w` -> `b` on `portaria_ref` (NATIONAL financing group).

Formula:
  total_cost = relative_weight * base_price

There is no outlier per-diem for ambulatory surgery: `diaria_eur` is null on
AMB weight rows and a day-case has no length of stay. The published
ambulatory price `price_sigic_eur` equals `relative_weight * base_price`
(e.g. 1.2275 * 2285 = 2804.84 for Portaria 254/2018), so this reproduces the
official AMB figure.

This is the GDH/AMB (surgical) tier. Medical day-hospital and dialysis are
tariff-priced and out of scope until the tariff Portaria is seeded (issue #7);
those episodes are not materialised by `sgd_hdi_altas_to_gdh_episode`, so they
never reach this job.

Provenance: `cost_type_concept_id` = `PROVENANCE.TYPE_CONCEPT_ID`. Currency:
EUR (`currency_concept_id = 44818568`). OMOP CDM 5.4 `Cost` has no
`cost_source_value`, so the tier label / portaria_ref are not stored on the
row (recoverable from the contemporaneous `acss_gdh_weight` row), matching the
inpatient job.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `acss.gdh_episode.gdh_episode_id` |  |
| `cost_event_id` | `acss.gdh_episode.visit_occurrence_id` |  |
| `cost_domain_id` |  | constant / default |
| `cost_type_concept_id` |  | constant / default |
| `currency_concept_id` |  | constant / default |
| `total_cost` | `acss.acss_gdh_weight.relative_weight` |  |
| `total_cost` | `acss.acss_base_price.base_price` |  |
| `drg_source_value` | `acss.gdh_episode.gdh_code` |  |
| `drg_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `drg_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_med_items_receita_to_cost`

**Reads:** `sgd.med_receitas`, `sgd.med_items_receita`, `omop_cdm_ohdsi.drug_exposure`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `sgd.med_receitas.num_episodio` | 1000002800000000000 + CAST(med_receitas_1.num_episodio AS BIGINT) * 1000 + row_number() OVER (PARTITION BY CASE WHEN (med_receitas_1.cod_modulo = 'URG') THEN 10000000000 WHEN (med_receitas_1.cod_modulo = 'CON') THEN 20000000000 WHEN (med_receitas_1.cod_modulo = 'INT') THEN 30000000000 WHEN (med_receitas_1.cod_modulo = 'HDI') THEN 40000000000 WHEN (med_receitas_1.cod_modulo = 'RAD') THEN 50000000000 WHEN (med_receitas_1.cod_modulo = 'LAB') THEN 60000000000 WHEN (med_receitas_1.cod_modulo = 'BLO') THEN 70000000000 END + med_receitas_1.num_episodio) |
| `cost_id` | `sgd.med_receitas.cod_modulo` | 1000002800000000000 + CAST(med_receitas_1.num_episodio AS BIGINT) * 1000 + row_number() OVER (PARTITION BY CASE WHEN (med_receitas_1.cod_modulo = 'URG') THEN 10000000000 WHEN (med_receitas_1.cod_modulo = 'CON') THEN 20000000000 WHEN (med_receitas_1.cod_modulo = 'INT') THEN 30000000000 WHEN (med_receitas_1.cod_modulo = 'HDI') THEN 40000000000 WHEN (med_receitas_1.cod_modulo = 'RAD') THEN 50000000000 WHEN (med_receitas_1.cod_modulo = 'LAB') THEN 60000000000 WHEN (med_receitas_1.cod_modulo = 'BLO') THEN 70000000000 END + med_receitas_1.num_episodio) |
| `cost_event_id` | `drug_exposure.drug_exposure_id` |  |
| `cost_domain_id` |  | 'Drug' |
| `cost_type_concept_id` |  | 32814 |
| `currency_concept_id` |  | 44818568 |
| `total_cost` | `sgd.med_items_receita.preco_pvp` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sgd.med_items_receita.linha_renovavel` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sgd.med_items_receita.qt` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sgd.med_receitas.num_copias` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |

## `sinus_med_items_receita_to_cost`

**Reads:** `sinus.med_receitas`, `sinus.med_items_receita`, `omop_cdm_ohdsi.drug_exposure`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `cost_id` | `sinus.med_receitas.num_episodio` | 1000002900000000000 + CAST(med_receitas_1.num_episodio AS BIGINT) * 1000 + row_number() OVER (PARTITION BY 80000000000 + med_receitas_1.num_episodio) |
| `cost_event_id` | `drug_exposure.drug_exposure_id` |  |
| `cost_domain_id` |  | 'Drug' |
| `cost_type_concept_id` |  | 32814 |
| `currency_concept_id` |  | 44818568 |
| `total_cost` | `sinus.med_items_receita.preco_pvp` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sinus.med_items_receita.linha_renovavel` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sinus.med_items_receita.qt` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |
| `total_cost` | `sinus.med_receitas.num_copias` | CASE WHEN (med_items_receita_1.linha_renovavel = 'N') THEN coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) ELSE coalesce(CASE WHEN (med_items_receita_1.qt = 0) THEN 1 ELSE med_items_receita_1.qt END, 1) * coalesce(CASE WHEN (med_receitas_1.num_copias = 0) THEN 1 ELSE med_receitas_1.num_copias END, 1) END * med_items_receita_1.preco_pvp |

## Cleaning

- `del_costs_with_no_event` — Delete Cost rows whose costed event no longer exists.
