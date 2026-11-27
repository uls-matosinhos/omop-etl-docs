# DEATH

## `sgd_ide_controle_to_death`

**Reads:** `sgd.ide_controle`, `sgd.ide_hospitalar`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `person.person_id` |  |
| `death_date` | `sgd.ide_controle.dta_obito` |  |
| `death_type_concept_id` |  | 32838 |

## `sinus_idu_obitos_to_death`

**Reads:** `sinus.car_cartao_ut`, `sinus.idu_obitos`, `omop_cdm_ohdsi.person`

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `person.person_id` |  |
| `death_date` | `sinus.idu_obitos.dta_obit` |  |
| `death_type_concept_id` |  | 32838 |

## Cleaning

- `del_deaths_with_no_person` — Delete Death rows that reference a non-existent person.
- `del_deaths_with_future_date` — Delete Death rows whose death date is in the future.
