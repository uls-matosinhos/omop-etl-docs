# PERSON

## `sgd_ide_hospitalar_to_person`

**Reads:** `sgd.ide_identificacao`, `sgd.ide_hospitalar`

Maps SClínico patient data to the OMOP CDM Person table.

This job combines patient demographic and identification information from two
SClínico tables: `IdeHospitalar` (aliased as `p`) and `IdeIdentificacao`
(aliased as `t`). These tables are joined on the `num_sequencial` column.

A `Person` record is created for each patient who has a non-null
`num_ident_regional`, which serves as the `person_id` and
`person_source_value` in the target table.

Key field mappings are as follows:
- `person_id`: from `p.num_ident_regional`
- `birth_datetime`: from `t.dta_nascimento` (also extracted for year, month, and day of birth)
- `gender_source_value`: from `t.sexo`
- `person_source_value`: from `p.num_ident_regional`
- `race_concept_id` and `ethnicity_concept_id` are defaulted to 0.
- `location_id` is set to NULL.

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

This job combines patient demographic and identification information from two
SClínico SINUS tables: `CarCartaoUt` (aliased as `t`) and `IduIdentUt`
(aliased as `p`). These tables are joined on the `nics` column.

A `Person` record is created for each patient who has a non-null `nir`
(Número de Identificação Regional), which serves as the `person_id` and
`person_source_value` in the target table.

Key field mappings are as follows:
- `person_id`: from `t.nir`
- `birth_datetime`: from `p.dta_nasc` (also extracted for year, month, and day of birth)
- `gender_source_value`: from `p.sexo`
- `person_source_value`: from `t.nir`
- `race_concept_id` and `ethnicity_concept_id` are defaulted to 0.
- `location_id` is set to NULL.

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
