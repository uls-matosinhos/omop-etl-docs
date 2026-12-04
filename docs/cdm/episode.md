# EPISODE

## `sgicm_ph_prescricoes_to_episode`

**Reads:** `sgicm.ph_prescricoes`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`

Maps protocol / combination-regimen lines of the inpatient/hospital pharmacy prescriptions
(sgicm.ph_prescricoes + sgicm.ph_med_pres, ph_med_pres.medicamento prefixed
PROTOCOL_MEDICAMENTO_PREFIX "0900", chnm NULL/0) to OMOP EPISODE (regimen level, OHDSI
Oncology OnRamp). sgicm_ph_prescricoes_to_drug_exposure EXCLUDES these lines; this job is
their destination. Joins, filters, dates, person, visit and id_modulo are a COPY of that drug
job (parity-tested).

* Grain (Option A): ONE episode per 0900 line. Course grouping (Option B) is NOT done.
* PRESCRIBED, not administered: episode_type_concept_id = 32838 'EHR prescription'.
  Contrast with the cito episodes (32882, derived from pharmacy preparation records).
* Regimen: episode_object_concept_id = STC(SgicmPrescProtocoloSemanticKey(medicamento)),
  valid rows, non-NULL target; more than one distinct valid target fails the job (data
  integrity error). OWNER DECISION (reversed from an earlier "no STC row = no episode" rule):
  NO STC row (unmapped / invalid / NULL target) = episode WITH episode_object_concept_id = 0,
  same "load it, flag it for curation" convention the drug_exposure jobs use for unmapped drug
  codes. No concept table is read.
* episode_concept_id = 32531 'Treatment Regimen'; episode_parent_id NULL.
* Dates: start = ph_med_pres.dt_inicio; end = coalesce(dt_fim, dt_inicio), raised to >= start
  and lowered to <= now (as the drug job). dt_fim semantics are an open clinical question.
* episode_source_value = raw ph_medicamentos.nome_cient (falls back to the medicamento code);
  it is never an STC key (keys are 'medicamento/<code>/regimen'), so omop_job's automatic
  STC resolution of episode_concept_id finds nothing and the constant 32531 stands.
* episode_id = KS.ORGANIZATION + KS.EPISODE.SGICM_PH_PRESCRICOES + id_modulo + prescricao * 100
  + ph_med_pres.linha (the SOURCE line number, not a batch-local row_number -- kept in lockstep
  with the drug_exposure job, see sclinico-to-omop#145), computed BEFORE STC filtering so
  curation does not shift ids. A linha above 99 in one
  prescricao fails the job (row-dependent guard) rather than colliding.
* episode_number = chronological rank per person WITHIN THIS JOB'S rows (start, end, id).
  Not global across the cito job or the amb job: a person's numbers can repeat across sources.
* No EPISODE_EVENT: the 0900 lines have no drug_exposure row to link.
* Overlap: a line reachable from both ph_prescricoes and ph_prescricoes_amb (colliding
  prescricao id spaces) yields one episode from each job (different keyspaces); a regimen
  also present as cito protocol episodes is a separate, unmeasured duplication. See
  docs/episode-regimen-stc-mapping.md.

### Source -> Target Mapping

| CDM Field                 | Source                                                  |
| :------------------------ | :------------------------------------------------------ |
| episode_id                | KS + id_modulo + prescricao*100 + ph_med_pres.linha     |
| person_id                 | cdm.visit_occurrence.person_id                          |
| episode_concept_id        | constant 32531 (Treatment Regimen)                      |
| episode_start_date        | ph_med_pres.dt_inicio                                   |
| episode_end_date          | coalesce(dt_fim, dt_inicio), clamped                    |
| episode_object_concept_id | STC(SgicmPrescProtocoloSemanticKey(medicamento)); no STC row = concept 0 |
| episode_number            | row_number per person by start, end, episode_id         |
| episode_type_concept_id   | 32838 (EHR prescription)                                |
| episode_source_value      | ph_medicamentos.nome_cient (else medicamento)           |

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm.ph_prescricoes.t_episodio` |  |
| `episode_id` | `sgicm.ph_med_pres.linha` |  |
| `episode_id` | `sgicm.ph_med_pres.prescricao` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## `sgicm_ph_prescricoes_amb_to_episode`

**Reads:** `sgicm.ph_prescricoes_amb`, `sgicm.ph_med_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`

Maps protocol / combination-regimen lines of the AMBULATORY pharmacy prescriptions
(sgicm.ph_prescricoes_amb + sgicm.ph_med_pres, medicamento prefixed
PROTOCOL_MEDICAMENTO_PREFIX "0900") to OMOP EPISODE (regimen level, OHDSI Oncology OnRamp).
sgicm_ph_prescricoes_amb_to_drug_exposure EXCLUDES these lines; this job is their
destination. Joins, filters, dates, person, visit and id_modulo are a COPY of that drug job
(parity-tested). Modelling decisions are those of sgicm_ph_prescricoes_to_episode (one
episode per line, PRESCRIBED not administered = type 32838, regimen via STC of
SgicmPrescProtocoloSemanticKey, no STC row = episode with episode_object_concept_id = 0
(owner decision, mirrors drug_exposure's unmapped-code convention), no EPISODE_EVENT,
episode_number per person within this job's rows), except:

* Prescription linkage: ph_med_pres.prescricao matches ph_prescricoes_amb.prescricao
  (priority 1) OR ph_prescricoes_amb.prescricao_hdia (priority 2, Hospital de Dia id space);
  a direct match wins, so a line never yields two episodes through this job.
* Dates: start = ph_prescricoes_amb.data_presc (must be within [REF_START_DATE, now]);
  end = coalesce(ph_med_pres.dt_fim, data_presc), raised to >= start and lowered to <= now.
* episode_id = KS.ORGANIZATION + KS.EPISODE.SGICM_PH_PRESCRICOES_AMB + id_modulo +
  ph_med_pres.prescricao * 100 + ph_med_pres.linha (the SOURCE line number, not a batch-local
  row_number -- kept in lockstep with the drug_exposure job, see sclinico-to-omop#145),
  computed BEFORE STC filtering. A linha above 99 fails the
  job. The visit is required (person_id comes only from it).
* id_modulo maps COD_MODULO short codes and T_EPISODIO words; 'MED' -> CON; as the drug job.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `amb_candidates.t_episodio` |  |
| `episode_id` | `sgicm.ph_med_pres.linha` |  |
| `episode_id` | `sgicm.ph_med_pres.prescricao` |  |
| `person_id` | `visit_occurrence.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## `sgicm_ph_cito_preparacao_to_episode`

**Reads:** `sgicm.ph_cito_preparacao`, `sgicm.ph_cito_protocolo_pres`, `sgicm.ph_medicamentos`, `omop_cdm_ohdsi.visit_occurrence`, `omop_cdm_ohdsi.drug_exposure`

Maps cytotoxic protocol treatment courses from the GlinTTHS cytotoxic module to the OMOP
Episode table (OMOP Oncology Extension). One EPISODE row = one treatment REGIMEN course of
one patient: a run of administration sessions (sgicm.ph_cito_preparacao) of one mapped
regimen. Each session's drug_exposure rows are linked to their episode by
sgicm_ph_cito_preparacao_to_episode_event.

The job has no iterator: it is rebuilt in full on every run (lypto deletes its own x_job
rows first), so --no-incremental is a no-op for it. It reads the LOADED data.drug_exposure
table, so it must run after the drug_exposure job; lypto orders that from the srcs
(topological sort), not from jobs.yaml order.

### Modelling decisions (owner decisions marked; the rest are assumptions, easy to change)

* **Level: regimen only (owner decision).** episode_concept_id = 32531 'Treatment Regimen'.
  No 'Cycle' child level; the cycle number stays in drug_exposure.sig ("Cycle N D1").
  episode_parent_id is NULL.
* **Regimen = the protocol label, never a drug (owner decision).** The label
  (ph_cito_preparacao.protocolo) is wrapped in SgicmCitoProtocoloSemanticKey (target
  "regimen") and looked up in the source_to_concept_map ONLY (valid rows, non-NULL target).
  No concept table is read and no regimen concept is hardcoded. OWNER DECISION (reversed from
  an earlier "no STC row = no episode" rule): a protocol with no such STC row (unmapped;
  supportive such as zoledronic acid, or simply not yet curated) still yields an episode, with
  episode_object_concept_id = 0 -- the same "load it, flag it for curation" convention the
  drug_exposure jobs already use for unmapped drug codes (framework default concept 0). More
  than one distinct valid target for one source_code still makes the job fail rather than pick
  one (that is a data integrity error, not an absence). Curate STC rows via render-stc. That
  the targets are HemOnc Regimen concepts is validated AFTER load (com.episode.regimen_target_qa,
  docs/episode-regimen-stc-mapping.md); uncurated (concept 0) episodes needing review are
  listed by com.episode.uncurated_regimen_episodes.
* **Course = (person, regimen_concept_id), split on regimen change or gaps -- CURATED
  protocols only (owner decision).** An UNCURATED session (concept 0) is NEVER grouped with
  any other session, curated or not, of the same protocol or a different one: each surviving
  uncurated session is its own one-session episode until the protocol is curated
  (com.episode.session_episodes rule 1). The prescription is NOT in the curated course key: a
  re-prescription of the same protocol continues the course. Sessions more than
  EPISODE_MAX_GAP_DAYS (com/episode.py, 90) apart start a new course; boundary inclusive.
  `grupo` does NOT split a course. An uncurated session interleaved in time does NOT split a
  curated course either (it is a wholly separate, ungrouped stream).
* **Regimens never overlap per patient (OHDSI Oncology OnRamp).** Rule and its open clinical
  question (a combination given as two protocols) are in com.episode.session_episodes and
  docs/episode-regimen-stc-mapping.md.
* **STC quirk.** omop_job auto-resolves episode_concept_id from episode_source_value through
  the STC. To keep episode_concept_id = 32531, episode_source_value carries the RAW protocol
  label (which is not an STC key). Do not curate an STC row whose source_code equals a raw
  protocol label.
* episode_source_concept_id is left at 0 (no concept source declared).
* Episodes exist only for sessions with >= 1 row in the LOADED data.drug_exposure (same set
  the event job uses), so no episode is event-less.
* episode_id = KS.ORGANIZATION + KS.EPISODE.SGICM_PH_CITO_PREPARACAO + min(id_modulo) +
  floor(min(id_prep) of the course) * 100 + ordinal. id_prep is a Float in source, so
  courses whose first sessions share an integer part (5.25, 5.75) are told apart by
  ordinal = row_number over (id_modulo, integer part) ordered by (first id_prep, person,
  course_no), 1..99 per integer part; more than 99 makes the job fail. STABILITY CAVEAT:
  the id follows the course's FIRST session, so it survives new later sessions but changes
  if the course's first session changes (a new earlier session, a changed regimen mapping or
  a shifted gap/regimen boundary) or, for fractional ids only, if a course with the same
  integer part and a lower first id_prep appears. Downstream must not treat episode_id as
  immutable across reruns after data shifts.
* episode_type_concept_id = 32882 'Standard algorithm from EHR' (verified in the Athena
  extract; rationale in com/episode.py). Constants are those of com/episode.py.
* **episode_number** = chronological rank of the regimen per person (start date, end date,
  episode_id as tie-break), 1..n.

### Source -> Target Mapping

| CDM Field                  | Source                                                      | Notes |
| :------------------------- | :---------------------------------------------------------- | :---- |
| episode_id                 | course: min(id_modulo), floor(min(id_prep))*100 + ordinal   | Synthetic |
| person_id                  | cdm.visit_occurrence.person_id                              | Via visit join |
| episode_concept_id         | constant 32531                                              | Treatment Regimen |
| episode_start_date         | min(ph_cito_preparacao.data_adm) of the course              | |
| episode_end_date           | max(ph_cito_preparacao.data_adm) of the course              | Last session, not planned end |
| episode_object_concept_id  | STC(SgicmCitoProtocoloSemanticKey(protocolo))               | STC target (curated HemOnc Regimen); no STC row = concept 0 (episode still written) |
| episode_number             | row_number per person by start, end, episode_id             | Regimen order |
| episode_type_concept_id    | 32882                                                       | Standard algorithm from EHR |
| episode_source_value       | min(ph_cito_preparacao.protocolo) of the course             | Raw label |

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `episode_id` | `sgicm_cito_flagged.id_modulo` |  |
| `person_id` | `sgicm_cito_flagged.person_id` |  |
| `episode_start_date` |  | constant / default |
| `episode_end_date` |  | constant / default |
| `episode_number` |  | constant / default |
| `episode_object_concept_id` |  | constant / default |
| `episode_type_concept_id` |  | constant / default |
| `episode_start_datetime` |  | constant / default |
| `episode_end_datetime` |  | constant / default |
| `episode_source_value` |  | constant / default |
| `episode_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, wrapper.episode_concept_id, source_to_concept_map_1.source_concept_id, 0) |
| `episode_source_concept_id` |  | 0 |

## Cleaning

- `del_episodes_with_no_person` — Delete Episode rows that reference a non-existent person.
