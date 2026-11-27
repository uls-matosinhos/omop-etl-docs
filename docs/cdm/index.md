# CDM tables

One section per OMOP CDM table populated by the ETL. Each table lists the jobs that write
into it, the source tables each job reads, and the column-level mapping traced from the ETL
definition. Cleaning jobs (`del_*`) that remove rows from a table are listed with it.

| CDM table | Jobs | Source systems |
|---|---|---|
| [person](person.md) | 2 | SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [observation_period](observation_period.md) | 2 | derived from CDM tables |
| [death](death.md) | 4 | SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [visit_occurrence](visit_occurrence.md) | 9 | SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [visit_detail](visit_detail.md) | 1 | SClínico Hospitalar (SGD) |
| [condition_occurrence](condition_occurrence.md) | 5 | SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [procedure_occurrence](procedure_occurrence.md) | 5 | SClínico Hospitalar (SGD) |
| [drug_exposure](drug_exposure.md) | 7 | SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD), SGICM (hospital pharmacy), auxiliary reference tables |
| [measurement](measurement.md) | 8 | Clinidata (current laboratory), Clinidata (legacy laboratory), SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [observation](observation.md) | 3 | derived from CDM tables |
| [note](note.md) | 8 | SAPE (nursing), SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [episode](episode.md) | 3 | SGICM (hospital pharmacy) |
| [episode_event](episode_event.md) | 1 | SGICM (hospital pharmacy) |
| [cost](cost.md) | 6 | ACSS-GDH reference, SClínico Cuidados Primários (SINUS), SClínico Hospitalar (SGD) |
| [care_site](care_site.md) | 1 | SClínico Hospitalar (SGD) |
| [condition_era](condition_era.md) | 1 | derived from CDM tables |
| [drug_era](drug_era.md) | 1 | derived from CDM tables |
