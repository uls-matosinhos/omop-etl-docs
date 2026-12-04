# Known limitations

Known issues of the current release, with their status. These are tracked in the
DARWIN EU® data quality review and are addressed in subsequent releases.

| Area | Limitation | Status |
|---|---|---|
| Conditions | Primary care problems coded in ICPC-2 are only partially mapped to standard concepts | mapping curation in progress |
| Measurement | Legacy laboratory (Clinidata) results have low mapping coverage and no units | mapping and unit catalogue in progress |
| Type concepts | Several tables use a single type concept for all records | central correction in progress |
| `*_source_concept_id` | Not populated (source values are kept in `*_source_value`) | planned backfill |
| Dates | A small number of implausible dates (before 1900 / in the future) | cleaning rule extension planned |
| `DOSE_ERA` | Not generated | under evaluation |
| `OBSERVATION` | Not populated in the current release | correction in progress |
| Episodes | Treatment episodes derived from hospital pharmacy prescriptions (SGICM) are not loaded in the December 2026 release; chemotherapy administration episodes are | correction in progress |
| Vocabulary | CPT4 not loaded | next vocabulary reload |
