# EPISODE_EVENT

## `sgicm_ph_cito_preparacao_to_episode_event`

**Reads:** `sgicm.ph_cito_preparacao`, `sgicm.ph_cito_protocolo_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.drug_exposure`

Links the drug_exposure rows written by sgicm_ph_cito_preparacao_to_drug_exposure to the EPISODE (treatment-regimen course) written by sgicm_ph_cito_preparacao_to_episode. Unmapped/supportive protocols now get an episode too (episode_object_concept_id = 0, owner decision), so their lines get an event like any other. EXCEPTION (no event): lines of the regimen that lost a same-day tie (silently; count them with com.episode.dropped_sessions). A line joins its session on (id_prep, person_id, protocolo): id_prep alone is not unique (two persons may share it; one id_prep may carry two protocols, and the same-day loser's line must NOT ride on the winner's episode). Emits DISTINCT (episode_id, event_id) pairs: drug_exposure_id casts id_prep to BIGINT (which ROUNDS a float) upstream, so fractional id_prep values can yield colliding drug_exposure_ids; without dedup those fan out (n colliding rows -> n*n events). The drug_exposure ids themselves are NOT changed here (pending owner decision). RESIDUAL, pre-existing: the drug job's row_number is ordered by medicamento only, so rows tied on it (same drug, several persons/protocols under one id_prep) get an arbitrary number; the loaded-table join on drug_exposure_id alone may then attach an event to a colliding row of another person. Not fixed (ids unchanged).

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm_cito_flagged.id_modulo` |  |
| `event_id` | `sgicm.ph_cito_preparacao.id_prep` |  |
| `event_id` | `sgicm.ph_cito_protocolo_pres.medicamento` |  |
| `event_id` | `sgicm.ph_cito_preparacao.t_episodio` |  |
