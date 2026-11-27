# EPISODE_EVENT

## `sgicm_ph_cito_preparacao_to_episode_event`

**Reads:** `sgicm.ph_cito_preparacao`, `sgicm.ph_cito_protocolo_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.drug_exposure`

Links the drug_exposure rows written by sgicm_ph_cito_preparacao_to_drug_exposure to the
EPISODE (treatment-regimen course) written by sgicm_ph_cito_preparacao_to_episode.
Unmapped/supportive protocols now get an episode too (episode_object_concept_id = 0, owner
decision), so their lines get an event like any other. EXCEPTION (no event): lines of the
regimen that lost a same-day tie (silently; count them with com.episode.dropped_sessions).
A line joins its session on (id_prep, person_id, protocolo): id_prep alone is not unique
(two persons may share it; one id_prep may carry two protocols, and the same-day loser's
line must NOT ride on the winner's episode).
Emits DISTINCT (episode_id, event_id) pairs: drug_exposure_id casts id_prep to BIGINT (which ROUNDS a float)
upstream, so fractional id_prep values can yield colliding drug_exposure_ids; without dedup
those fan out (n colliding rows -> n*n events). The drug_exposure ids themselves are NOT
changed here (pending owner decision). RESIDUAL, pre-existing: the drug job's row_number is
ordered by medicamento only, so rows tied on it (same drug, several persons/protocols under
one id_prep) get an arbitrary number; the loaded-table join on drug_exposure_id alone may then
attach an event to a colliding row of another person. Not fixed (ids unchanged).

Grouping (course = person + regimen_concept_id, split on regimen change and on gaps larger
than EPISODE_MAX_GAP_DAYS, CURATED sessions only; an UNCURATED session (concept 0) is never
grouped with any other session at all -- one episode per session, owner decision; regimens
never overlap per patient) is shared with the episode job via
com/episode.py, so episode_id matches by construction. event_id re-derives drug_exposure_id
with the drug_exposure job's formula (a copy of its joins/filters/id formula in com.episode, guarded by a parity test) and is then
INNER JOINED to the loaded data.drug_exposure table on drug_exposure_id, so only rows that
actually exist are linked. Why: the framework's finalize adds STC outer joins + WHERE
stc.invalid_reason IS NULL to the drug_exposure job only, and row_number is computed before
that filter; re-implementing it here would duplicate framework behaviour and drift. The
loaded table is the single source of truth. Drug lines of a regimen that lost a same-day tie
(see com.episode.session_episodes) get no event; unmapped/supportive protocol lines DO get one
now (their episode carries concept 0).

The job has no iterator: it is rebuilt in full on every run (lypto deletes its own x_job
rows first), so --no-incremental is a no-op for it. It must run after the drug_exposure job;
lypto orders that from the srcs (topological sort), not from jobs.yaml order. If the id
formula changes, change BOTH it and com.episode.drug_exposure_id; the parity test asserts the ids equal.

| CDM Field                       | Source                                              |
| :------------------------------ | :-------------------------------------------------- |
| episode_id                      | com.episode.session_episodes (course of the session) |
| event_id                        | drug_exposure_id, as in the drug_exposure job        |
| episode_event_field_concept_id  | 1147094 drug_exposure.drug_exposure_id (verified)     |

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm_cito_flagged.id_modulo` |  |
| `event_id` | `sgicm.ph_cito_preparacao.id_prep` |  |
| `event_id` | `sgicm.ph_cito_protocolo_pres.medicamento` |  |
| `event_id` | `sgicm.ph_cito_preparacao.t_episodio` |  |
