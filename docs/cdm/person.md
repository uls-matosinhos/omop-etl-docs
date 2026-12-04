# PERSON

## `sgd_ide_hospitalar_to_person`

**Reads:** `sgd.ide_identificacao`, `sgd.ide_hospitalar`

Maps SClínico patient data to the OMOP CDM Person table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `sgd.ide_hospitalar.num_ident_regional` |  |
| `year_of_birth` | `sgd.ide_identificacao.dta_nascimento` |  |
| `month_of_birth` | `sgd.ide_identificacao.dta_nascimento` |  |
| `day_of_birth` | `sgd.ide_identificacao.dta_nascimento` |  |
| `birth_datetime` | `sgd.ide_identificacao.dta_nascimento` |  |
| `race_concept_id` |  | constant / default |
| `ethnicity_concept_id` |  | constant / default |
| `location_id` |  | constant / default |
| `person_source_value` | `sgd.ide_hospitalar.num_ident_regional` |  |
| `gender_source_value` | `sgd.ide_identificacao.sexo` |  |
| `gender_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `gender_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `gender_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `race_source_concept_id` |  | 0 |
| `ethnicity_source_concept_id` |  | 0 |

## `sinus_idu_ident_ut_to_person`

**Reads:** `sinus.car_cartao_ut`, `sinus.idu_ident_ut`

Maps patient data from the SClínico SINUS module to the OMOP CDM Person table.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `person_id` | `sinus.car_cartao_ut.nir` |  |
| `year_of_birth` | `sinus.idu_ident_ut.dta_nasc` |  |
| `month_of_birth` | `sinus.idu_ident_ut.dta_nasc` |  |
| `day_of_birth` | `sinus.idu_ident_ut.dta_nasc` |  |
| `birth_datetime` | `sinus.idu_ident_ut.dta_nasc` |  |
| `race_concept_id` |  | constant / default |
| `ethnicity_concept_id` |  | constant / default |
| `location_id` |  | constant / default |
| `person_source_value` | `sinus.car_cartao_ut.nir` |  |
| `gender_source_value` | `sinus.idu_ident_ut.sexo` |  |
| `gender_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `gender_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `gender_source_concept_id` | `concept.concept_id` | coalesce(concept_1.concept_id, 0) |
| `race_source_concept_id` |  | 0 |
| `ethnicity_source_concept_id` |  | 0 |
