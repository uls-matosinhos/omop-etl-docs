# CONDITION_ERA

## `to_condition_era`

**Reads:** `omop_cdm_ohdsi.condition_occurrence`

Derive ConditionEra rows by collapsing ConditionOccurrence records into continuous windows.

Implements the standard OHDSI condition-era algorithm described at
https://ohdsi.github.io/CommonDataModel/sqlScripts.html#Condition_Eras.

The algorithm:

1. Builds a base set of condition events from CONDITION_OCCURRENCE, defaulting
   a missing ``condition_end_date`` to ``condition_start_date + 1`` day.
2. Applies a 30-day persistence window – condition occurrences separated by
   ≤ 30 days (end date padded by 30 days) are merged into a single era.
3. Uses a sequence of CTEs (``e1``, ``e2``, ``e_subquery``,
   ``cteCondEndDates``, ``cteConditionEnds``) to pair each start event with
   its corresponding end event.
4. Produces one output row per era containing ``condition_era_start_date``,
   ``condition_era_end_date``, and ``condition_occurrence_count``.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `condition_occurrence.person_id` |  |
| `condition_concept_id` | `condition_occurrence.condition_concept_id` |  |
| `condition_start_date` | `condition_occurrence.condition_start_date` |  |
| `era_end_date` |  | min("cteCondEndDates".end_date) |
