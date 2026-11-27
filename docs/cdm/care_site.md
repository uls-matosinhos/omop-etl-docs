# CARE_SITE

## `sgd_sys_especialidades_to_care_site`

**Reads:** `sgd.sys_especialidades`, `sgd.sys_novas_especialidades`

Transforms and maps data from Sclinico SysEspecialidades and
SysNovasEspecialidades tables to the OMOP CDM CareSite table.

This job joins specialty information from `SysEspecialidades` (e.g., specialty
code, description) with `SysNovasEspecialidades` (which appears to map old
specialty codes to new ones) to populate the fields of the `CareSite` table.
Each specialty is treated as a care site.

**Column mapping**

| CDM column | Source | Note |
|---|---|---|
| `care_site_id` | `sgd.sys_especialidades.cod_especialidade` |  |
| `care_site_name` | `sgd.sys_especialidades.des_especialidade` |  |
| `care_site_source_value` |  | constant / default |
| `place_of_service_source_value` | `sgd.sys_especialidades.cod_especialidade` |  |
| `place_of_service_concept_id` | `source_to_concept_map.target_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
| `place_of_service_concept_id` | `source_to_concept_map.source_concept_id` | coalesce(source_to_concept_map_1.target_concept_id, NULL, source_to_concept_map_1.source_concept_id, 0) |
