# DEATH

## `sgd_ide_controle_to_death`

**Reads:** `sgd.ide_controle`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` |  | constant / default |
| `death_date` |  | constant / default |
| `death_type_concept_id` |  | 32817 |

## `sinus_idu_obitos_to_death`

**Reads:** `sinus.car_cartao_ut`, `sinus.idu_obitos`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` |  | constant / default |
| `death_date` |  | constant / default |
| `death_type_concept_id` |  | 32817 |

## Cleaning

- `del_deaths_with_no_person` — Delete Death rows that reference a non-existent person.
- `del_deaths_with_future_date` — Delete Death rows whose death date is in the future.
- `del_duplicate_deaths` — Keep one DEATH row per person: the earliest date, ties broken by x_id.
