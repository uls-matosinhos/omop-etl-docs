# MEASUREMENT

## `sinus_cli_items_resultado_to_measurement`

**Reads:** `sinus.cli_items_resultado`, `sinus.mcdt_res_detalhe`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sinus.cli_items_resultado.cli_item_resultado_id` |  |
| `person_id` | `sinus.car_cartao_ut.nir` |  |
| `measurement_date` | `sinus.cli_items_resultado.data_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `sinus.cli_items_resultado.resultado` |  |
| `visit_occurrence_id` |  | constant / default |
| `measurement_datetime` | `sinus.cli_items_resultado.data_registo` |  |
| `measurement_source_value` | `sinus.cli_items_resultado.outro_mcdt` |  |
| `measurement_source_value` | `sinus.cli_items_resultado.item_mcdt_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` | `sinus.cli_items_resultado.item_mcdt_id` |  |
| `unit_source_value` | `sinus.cli_items_resultado.unidade` |  |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sinus_cli_prog_registo_to_measurement`

**Reads:** `sinus.cli_prog_registo`, `sinus.car_cartao_ut`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sinus.cli_prog_registo.prog_registo_id` |  |
| `person_id` | `sinus.car_cartao_ut.nir` |  |
| `measurement_date` | `sinus.cli_prog_registo.data_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `sinus.cli_prog_registo.valor` |  |
| `visit_occurrence_id` | `sinus.cli_prog_registo.episodio` |  |
| `measurement_datetime` | `sinus.cli_prog_registo.data_registo` |  |
| `measurement_source_value` | `sinus.cli_prog_registo.tipo_dado_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `sgd_sys_diagnosticos_doente_metastasis_to_measurement`

**Reads:** `sgd.sys_diagnosticos_doente`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.visit_occurrence`

Metastasis as a MEASUREMENT (OHDSI OnRamp / Oncology 'Cancer Modifier').

Same source as sgd_sys_diagnosticos_doente_to_condition_occurrence. ICD-10
secondary malignant neoplasms (com.metastasis.METASTASIS_MEASUREMENT_PREFIXES,
C77-C79) become one measurement each; the condition job drops C78/C79.
OPEN USER QUESTION - C77 (lymph nodes): owner decided BOTH tables (it can be
a lymphoma); to make this C78/C79 only, edit that one constant line.

The concept is resolved ONLY through the semantic key and the STC:
measurement_source_value = 'versao:diagnostico/icd10:c787/measurement' ->
Cancer Modifier concept (Measurement domain); unmapped -> 0. Nothing here
hardcodes it. See docs/jobs.md for the STC rows to load. STC handling is
SingleStcOmopJob's: one active row per source_code (lowest target_concept_id),
so several active rows never duplicate; a code with only invalid rows stays,
unmapped.

Fields:
  measurement_id          KS.ORGANIZATION + KS.MEASUREMENT.<slot> + the source
                          row's x_id: deterministic, independent of batch
                          composition, no row_number(). ASSUMPTION (unverified):
                          x_id is stable while the landed sys_diagnosticos_doente
                          rows are not re-ingested; the table has no natural
                          key. Re-ingest => reload with --no-incremental.
  measurement_datetime    dta_registo verbatim; NULL when dta_registo is NULL.
  measurement_date        date(dta_registo); when dta_registo is NULL, the
                          visit's start date (else end date), as the condition
                          job does (its clamp is NOT applied to a real
                          dta_registo, so date and datetime always agree).
                          Needed because the condition job drops C78/C79 rows
                          whatever their date: skipping the undated ones here
                          would lose them from every table. No dta_registo AND
                          no loaded visit => no date => row skipped (the only
                          remaining loss). RUN ORDER: after the visit jobs.
  value_as_concept_id     9191 'Positive', always.
  type concept            32817 'EHR' (verified). The repo default 32838 is
                          'EHR prescription', wrong for a diagnosis, so not reused.
  measurement_event_id    NOT emitted. C78/C79 have no condition row to link to,
                          and a C77 condition id is a per-batch row_number,
                          not derivable here. (Locked omop_schemas 5.9.2 has the
                          column as BIGINT; the >=5.6.0 floor and the installed
                          test env are INT32.)

INCREMENTAL: iterator dta_registo (source) and checkpoint measurement_datetime
(= dta_registo) are the same instant, so the executor's `> checkpoint` delete
and reload windows coincide exactly (no duplicate ids at the boundary).
The visit is joined deduplicated (min start / min end per visit_occurrence_id),
so a repeated visit id never duplicates a measurement.
Undated rows (fallback date) are unreachable incrementally: the executor
filters the source with `dta_registo > checkpoint` and NULL never passes.
They are loaded by a full (--no-incremental) load and, because their
measurement_datetime is NULL, are never matched by the executor's
`measurement_datetime > checkpoint` delete: they persist, are not duplicated,
and undated rows that first arrive after a full load wait for the next full
load. (Giving them a fallback datetime instead would make the delete wipe
them on every incremental run with nothing to reload them: worse.)
overwrite_lag = 30 days re-reads the last 30 days each run, so rows arriving
late (dta_registo <= checkpoint but > checkpoint - 30d) are kept; older late
rows are lost until a --no-incremental reload. A --no-incremental reload is
also REQUIRED after STC changes: measurement_concept_id is fixed at load time.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `sgd.sys_diagnosticos_doente.x_id` |  |
| `person_id` |  | constant / default |
| `measurement_date` | `sgd.sys_diagnosticos_doente.dta_registo` |  |
| `measurement_datetime` | `sgd.sys_diagnosticos_doente.dta_registo` |  |
| `measurement_type_concept_id` |  | constant / default |
| `visit_occurrence_id` | `sgd.sys_diagnosticos_doente.num_episodio` |  |
| `visit_occurrence_id` | `sgd.sys_diagnosticos_doente.cod_modulo` |  |
| `measurement_source_value` |  | constant / default |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` |  | constant / default |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, wrapper.value_as_concept_id, anon_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, wrapper.value_as_concept_id, anon_1.source_concept_id, 0) |

## `clinidata_dt_resultado_to_measurement`

**Reads:** `clinidata_sbe.dtresultado`, `clinidata_sbe.dtanalextra`, `clinidata_sbe.dtanalise`, `clinidata_sbe.dtdoente`, `clinidata_sbe.dtcartao`, `clinidata_sbe.tbarubver`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`, `omop_cdm_ohdsi.visit_occurrence`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `clinidata_sbe.dtanalextra.navn` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `clinidata_sbe.dtanalextra.datarealizacao` |  |
| `operator_concept_id` |  | constant / default |
| `value_as_number` | `clinidata_sbe.dtresultado.resultado` |  |
| `visit_occurrence_id` | `clinidata_sbe.dtdoente.numepisodio` |  |
| `visit_occurrence_id` | `clinidata_sbe.dtdoente.modulo` |  |
| `measurement_datetime` | `clinidata_sbe.dtanalextra.datarealizacao` |  |
| `measurement_type_concept_id` |  | 0 |
| `measurement_source_value` | `clinidata_sbe.dtresultado.vrubrica` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` | `clinidata_sbe.tbarubver.unidt` |  |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` | `clinidata_sbe.dtresultado.resultado` |  |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `clinidata_new_dtw_test_result_to_measurement`

**Reads:** `clinidata.dtw_test_result`, `clinidata.dtw_exam_result`, `clinidata.dtw_episode_exam`, `clinidata.dtw_episode`, `clinidata.dtw_patient_institution`, `clinidata.dtv_ext_patient_episode`, `clinidata.tbw_ext_patient_episode_type`, `clinidata.tbw_ex_version_comp`, `clinidata.tbw_ex_unit`, `clinidata.dtw_test_result_micro`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

Map native MaxData lab results (``dtw_test_result`` and its join graph) to
OMOP MEASUREMENT, for sites that carry no ``clinidatares``/``clinidatares_2``
convenience view over that schema.

ULS Matosinhos is the confirmed case: a full live-schema reflection found
zero matches for either view name anywhere in its Oracle schema (only the
underlying normalized MaxData LIS tables exist there; see
clinidata-new-schemas#38). This REPLACES the retired
``clinidata_new_clinidatares_to_measurement`` job (chtmadlab-only; deleted
because chtmadlab was the only site it could ever run against), reproducing
the SAME chemistry-result partition by joining the normalized schema
directly. The real chtmadlab ``clinidatares`` VIEW DEFINITION (the "curadoria
query", supplied by the requester) is the ground truth for which
tables/columns/joins/filters reconstruct each of the old view's output
columns - cross-checked column-by-column against ULSM's own reflected
schema.

### Why the SClinico bridge still applies here
The KEYSPACE docstring (``com/enum.py``) warns that NATIVE ``dtw_*``/``dbb_*``
tables normally reach the person via a SEPARATE bridge
(``dtw_patient_id_by_patient`` + ``person_crosswalk_cte``) and get a MINTED
visit, because most of those tables carry no SClinico identifiers at all.
Lab results are the EXCEPTION: the curadoria query itself outputs
``numprocesso``/``numepisodio``/``modulo`` columns, proving chtmadlab's own
view reconstructs the SClinico identifiers from this same normalized schema.
The columns it uses to do so:
  * ``numprocesso``  <- ``dtw_patient_institution.ext_patient_code``
  * ``numepisodio``  <- ``dtv_ext_patient_episode.ext_patient_episode_code``
  * ``modulo``       <- ``tbw_ext_patient_episode_type.code``
So this job rides the SAME SClinico patient/visit spine the retired
clinidatares job used (``IdeHospitalar`` + the
``ORG + build_mapping(modulo) + numepisodio`` visit formula), not the native
crosswalk/minted-visit path - that path is for tables (blood-bank ``dbb_*``)
that have no equivalent bridge columns.

### Source -> Target Mapping
| CDM field                | Source                                    | Notes |
| :---                     | :---                                      | :--- |
| measurement_id           | ks + dtw_test_result.id                   | see (b) |
| person_id                | IdeHospitalar.num_ident_regional          | joined on numprocesso |
| visit_occurrence_id      | modulo + numepisodio                      | standard SClinico visit formula |
| measurement_date         | COALESCE(collection_date, processing_start_date, dtw_episode.start_date) | see (i) |
| operator_concept_id      | parsed from normal_value's censoring prefix | see (d), shared helper |
| value_as_number          | dtw_test_result.normal_value (numeric coercion) | see (d) |
| measurement_source_value | dtw_test_result.ex_test_id                | ClinidataNewMeasurementSemanticKey -> STC, see (c) |
| unit_source_value        | tbw_ex_unit.name (via traditional_unity_id) | ClinidataNewMeasurementUnitSemanticKey(num_rubrica=ex_test_id) -> STC, see (c), (h) |
| value_source_value       | NULL                                      | suppressed, see (f) |

### (a) Join graph (curadoria-query branch 1 only; branches 2/3 are pending-
order placeholder rows with every clinical column NULL and are already
excluded by the ``normal_value`` filter below, exactly as the old view's
``resultado`` filter excluded them from its output)
```
dtw_test_result (tr)
  -> dtw_exam_result (er)            tr.exam_result_id = er.id
  -> dtw_episode_exam (ee)           er.episode_exam_id = ee.id
  -> dtw_episode (ep)                ee.episode_id = ep.id
  -> dtw_patient_institution (pi)    (pi.patient_id, pi.institution_id) = (ep.patient_id, ep.institution_id)
  -> dtv_ext_patient_episode (dep)   ep.ext_patient_episode_id = dep.id
  -> tbw_ext_patient_episode_type (pet)  dep.ext_patient_episode_type_id = pet.id
  -> tbw_ex_version_comp (evc)       (evc.ex_version_id, evc.ex_test_id) = (er.last_version_exam_id, tr.ex_test_id)
  -> tbw_ex_unit (unit), OUTER       evc.traditional_unity_id = unit.id
  -> dtw_test_result_micro (micro), OUTER, anti-joined  micro.test_result_id = tr.id
  -> IdeHospitalar (h), DEDUPED first (see (g))  safe_bigint(pi.ext_patient_code) = h_dedup.num_processo
  -> cdm.Person (p)                  p.person_id = h_dedup.num_ident_regional
```
Every join above is INNER except ``unit`` (``traditional_unity_id`` is
nullable - a rubric with no configured unit still keeps its result) and
``micro`` (existence-only anti-join, see below). All INNER joins therefore
drop a source row with no match.

No hop through ``tbw_ex_test``/``tbw_ex_exam`` for the join graph itself:
``tbw_ex_exam`` still has no model in ``clinidata_new_schemas``, and even
though ``tbw_ex_test`` now does (used by the CONCEPT job below), this job
does not need it either. The old ULSM-reflection draft of this job routed
``tr.ex_test_id -> et.id``, ``et.exam_id -> ex.id``, ``ex.version_id ->
evc.ex_version_id`` through those two catalog tables; the landed schema
reaches the same ``evc`` row without them, since ``dtw_exam_result`` already
carries the exam-version FK directly on ``last_version_exam_id`` (NOT
``version``, which is an unrelated optimistic-lock row-version counter), and
``dtw_test_result.ex_test_id`` already holds the same identity value
``tbw_ex_test.id`` would. This route is arguably MORE correct than the
original draft's static ``tbw_ex_exam.version_id`` hop: ``last_version_exam_id``
reflects the version actually used for THIS historical result.

### (b) measurement_id
Unlike ``clinidatares`` (KEYLESS - the retired job minted a dense
``row_number()`` ordinal for exactly this reason), each ``dtw_test_result``
row already carries a real numeric surrogate PK (``id``, ``NUMBER(12,0)``,
one row per rubric/test result). No ordinal needs minting here: ``ks + tr.id``
is already dense, content-stable, and reproducible across builds.

### (c) Filters (the curadoria-query WHERE, PLUS what the view baked in silently)
A source row is kept only when it is:
  * a CHEMISTRY result - no matching ``dtw_test_result_micro`` row
    (``micro.id IS NULL``). At this schema, microbiology detail lives in a
    SEPARATE child table instead of denormalized columns, so "no micro row"
    is the chemistry-only partition. Microbiology remains OUT OF SCOPE for
    this release.
  * a row with a usable result and person key - ``normal_value``
    non-empty/non-null and ``ext_patient_code`` non-null.
  * VALIDATED - ``dtw_episode_exam.validated >= 4``. chtmadlab's
    ``clinidatares`` VIEW baked this gate into its own WHERE clause, so it
    was always live for chtmadlab even though the old job never expressed it
    in code. This schema has no such view, so the gate MUST be made explicit
    here, or these measurements would include un-validated/pending results
    that chtmadlab's view never emitted. DBA MUST CONFIRM ``4`` is still the
    correct validated-or-above threshold at every site this job runs against
    (chtmadlab's own catalog value, carried over as the best-available
    candidate).
  * ACTIVE and not orphaned - ``dtw_episode_exam.active IS TRUE``,
    ``dtw_episode_exam.deleted_by_parent IS FALSE``, ``dtw_episode.active IS
    TRUE``.
    DBA MUST CONFIRM these three against the curadoria query text; they were
    not directly visible as WHERE predicates in the supplied query (which
    selects against chtmadlab's already-filtered VIEW) but are the standard
    MaxData "not soft-deleted" gate on every native ``dtw_*`` header row - a
    row failing them would not exist in ANY per-site view either.
  * ON THE BULLETIN - ``tbw_ex_version_comp.show_in_bulletin IS TRUE``. Excludes
    internal/QC-only rubric versions that a lab never reports out. DBA MUST
    CONFIRM this predicate is actually load-bearing (it narrows
    TbwExVersionComp, not the result row itself).

### (g) IdeHospitalar dedup - num_processo has no SCHEMA-level uniqueness
``IdeHospitalar.num_processo`` carries no uniqueness CONSTRAINT (only
``num_sequencial`` does - it FKs to ``IdeIdentificacao.num_sequencial``),
and the original ``clinidata-sclinico-to-omop`` job joined it the same way,
unguarded (``clinidata_dt_resultado.py``, ``c.numprocesso == h.num_processo``).
CONFIRMED (site DBA): in practice ``num_processo`` never collides across
patients. ``h_dedup`` below is kept anyway as a defensive no-op - picking
the lowest ``num_ident_regional`` deterministically for a hypothetical
collision instead of fanning one ``dtw_test_result`` row into multiple
MEASUREMENT rows under the same ``measurement_id``, mirroring
``com/func.py``'s ``person_crosswalk_cte`` guard against this exact class
of non-unique bridge key. Costs nothing when the key is in fact unique.

### DBA MUST CONFIRM (ported/assumed, not independently re-verified)
* ``ext_patient_code`` (numprocesso) -> ``IdeHospitalar.num_processo``
  resolves 1:1 to a single ``num_ident_regional`` - CONFIRMED, see (g).
* ``tbw_ex_version_comp.traditional_unity_id`` (not
  ``international_unity_id``) is the unit actually reported; swap if a
  site's bulletin convention differs.
* ``dtw_test_result.ex_test_id`` is treated as the rubric identity, the same
  semantic role the retired job gave ``clinidatares.num_rubrica`` (different
  id space - MaxData's own internal test surrogate, not a pre-migration
  catalog number). Used directly here rather than via a joined
  ``tbw_ex_test.id``, since ``measurement_source_value`` only needs the
  identity value, not the catalog name; same identity value either way (see
  (a)). ``jobs/concept/clinidata_new_dtw_test_result.py``'s
  ``clinidata_new_rubrica_to_concept`` sources the SAME ``ex_test_id`` into
  CONCEPT so ``source_to_concept_map`` resolves it, joining ``TbwExTest``
  there for the real ``concept_name``.

### (d) Censored / signed numeric results
Delegates to the shared ``parse_censored_numeric`` helper (``com/func.py``).
``normal_value`` may carry a ``<``/``<=``/``>``/``>=`` prefix or be a plain
signed number; a value that is not numeric after stripping any operator
yields NULL for both ``value_as_number`` and ``operator_concept_id``.

### (h) ``unit_source_value`` folds in the rubric identity, and is sanitized
``num_rubrica`` (``ex_test_id``) is folded into the unit key alongside
``unidade`` - without it, two rubrics that happen to share a unit label
(e.g. "mg/dL") would render as ONE ``unit_source_value`` row with no way to
tell, from the source values alone, which measurement(s) it belongs to.
``unidade`` is also sanitized (``/`` and ``:`` replaced with ``_``) before
entering the key: those characters are the key's OWN delimiters, and a raw
"mg/dL" would corrupt the string that ``render-stc``'s
``split_part(source_value, '/', N)`` parses (measured on real
sclinico-to-omop production data - a unit's own ``/`` shifted every field
after it, resolving the wrong ``dst_key``). Mirrors sclinico-to-omop's
``SinusMcdtUnitSemanticKey(mcdt=...)`` + ``outro_mcdt_label``/``unidade_label``
fixes (c0e7054).

### (i) ``measurement_date``/``measurement_datetime`` fallback chain
``dtw_episode_exam.collection_date`` is NEVER populated at ULS Matosinhos
(0 of 15,915,058 joined rows, confirmed against production -
clinidata-new-sclinico-to-omop#73), so using it alone left every
MEASUREMENT row from this job with a NULL date. Falls back through
``processing_start_date`` (~100% populated at this site) to
``dtw_episode.start_date`` - the only column in the whole join graph the
schema itself guarantees ``NOT NULL``, so every site keeps a usable date
even where the more specific columns are unpopulated. Order picked by
specificity: the more granular the timestamp, the closer to the actual
clinical event.

### (f) ``value_source_value`` is suppressed - disclosure control
``normal_value`` is unbounded free text, render-stc renders one row per
distinct ``*_source_value`` into the site vocabulary repo, so emitting it
would leak every distinct free-text clinical result as a vocabulary source
code (measured impact on the identical construct: sclinico-to-omop
``62d9fe1``). ``value_source_value`` is ``NULL``; the numeric content is
already carried by ``value_as_number``.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` | `clinidata.dtw_test_result.id` |  |
| `person_id` | `person.person_id` |  |
| `measurement_date` | `clinidata.dtw_episode_exam.collection_date` |  |
| `measurement_date` | `clinidata.dtw_episode_exam.processing_start_date` |  |
| `measurement_date` | `clinidata.dtw_episode.start_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode_exam.collection_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode_exam.processing_start_date` |  |
| `measurement_datetime` | `clinidata.dtw_episode.start_date` |  |
| `measurement_type_concept_id` |  | constant / default |
| `operator_concept_id` | `clinidata.dtw_test_result.normal_value` |  |
| `value_as_number` | `clinidata.dtw_test_result.normal_value` |  |
| `visit_occurrence_id` | `clinidata.dtv_ext_patient_episode.ext_patient_episode_code` |  |
| `visit_occurrence_id` | `clinidata.tbw_ext_patient_episode_type.code` |  |
| `measurement_source_value` | `clinidata.dtw_test_result.ex_test_id` |  |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` | `clinidata.tbw_ex_unit.name` |  |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |
| `value_source_value` | `clinidata.dtw_test_result.normal_value` |  |
| `value_as_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `value_as_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |

## `note_ecog_to_measurement`

**Reads:** `omop_cdm_ohdsi.note`

ECOG performance status score (0-4) mined from free-text clinical notes.

Companion of note_ecog_to_observation (same regex hit, same person / date /
visit): that job carries the pre-coordinated grade concept, this one the
numeric score. Reads the already-loaded NOTE table, so it covers every note
source loaded by the *_to_note jobs. RUN ORDER: after every *_to_note job.
The regex (see sclinico_to_omop_falcon.com.ecog) skips what it cannot resolve:
ranges, dates, negations, units, ECOG inside words, scores outside 0-4. At
most one measurement per note (the first mention).

Fields:
  measurement_concept_id  ONLY through the STC: measurement_source_value
                          'escala/ecog/measurement' -> LOINC 89247-1 'ECOG
                          Performance Status score' (concept 36305384,
                          Measurement, standard; see docs/jobs.md). No STC
                          row -> 0.
  value_as_number         the score, 0-4. unit_concept_id stays 0 (no unit).
  measurement_id          note_id + KS.MEASUREMENT.NOTE_ECOG: deterministic,
                          so the source note is recoverable as
                          measurement_id - KS.MEASUREMENT.NOTE_ECOG.
  type concept            32858 'NLP'.

PRIVACY / PROVENANCE: no *_source_value carries note text, and value_source_value
stays NULL. The note id is NOT written to a *_source_value column either:
render-stc publishes one vocabulary source row per DISTINCT *_source_value, so
a per-note id would mint one STC row per measurement (see sinus_cli_items_resultado).
measurement_event_id, the proper CDM 5.4 link to the note, is INT32 in the
installed omop_schemas and cannot hold the bigint note_id.

INCREMENTAL: iterator note_date and checkpoint measurement_date are the same
date; overwrite_lag = 30 days re-reads the last 30 days each run, so notes
arriving late are kept (older late notes need --no-incremental). A
--no-incremental reload is REQUIRED after STC changes.

Unverified in production: the regex was checked on PostgreSQL 15 over string
literals only (see the test notes), not over real notes.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `measurement_id` |  | constant / default |
| `person_id` | `note.person_id` |  |
| `measurement_date` |  | constant / default |
| `measurement_type_concept_id` |  | constant / default |
| `value_as_number` |  | constant / default |
| `visit_occurrence_id` | `note.visit_occurrence_id` |  |
| `measurement_datetime` |  | constant / default |
| `measurement_source_value` |  | constant / default |
| `measurement_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `measurement_source_concept_id` |  | 0 |
| `unit_source_value` |  | constant / default |
| `unit_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(anon_1.target_concept_id, NULL, anon_1.source_concept_id, 0) |
| `unit_source_concept_id` |  | 0 |

## Cleaning

- `del_measurements_with_no_person` — Delete Measurement rows that reference a non-existent person.
- `del_measurements_with_future_date` — Delete Measurement rows whose measurement date is in the future.
