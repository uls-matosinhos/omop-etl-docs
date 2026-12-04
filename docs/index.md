# ULSM OMOP CDM — ETL documentation

**Data partner:** Unidade Local de Saúde de Matosinhos (ULSM), Porto, Portugal
**CDM version:** OMOP CDM v5.4
**Network:** DARWIN EU®

This site documents how the ULSM OMOP CDM is built: which source systems feed it,
how each source table is mapped to each CDM table, which cleaning rules are applied,
and which vocabularies are used. It describes the ETL logic only; it contains no
patient data and no record counts.

!!! note "Version"
    Generated on 2026-12-04 from the ETL definition in lakehouse `v26.7.0-rc.37` (pipeline `omop_cdm_ohdsi`), the version that built the December 2026 release.

## Scope of the database

ULSM is an integrated local health unit covering the Matosinhos region (Porto
metropolitan area). The CDM combines **primary and secondary care**:

- hospital care (inpatient, outpatient consultations, emergency, ICU) from SClínico Hospitalar;
- primary care from SClínico Cuidados Primários (SINUS);
- nursing records (SAPE);
- hospital pharmacy, including chemotherapy (SGICM);
- laboratory results (Clinidata, legacy and current platforms).

See [Source systems](sources.md) for the full list.

## How the CDM is built

The ETL runs as a set of declarative jobs on the ULSM data lakehouse:

1. **Ingress** — source tables are copied unchanged into staging schemas inside the
   ULSM data warehouse (one schema per source system).
2. **Transform** — one job per *(source table → CDM table)* pair maps the staged rows
   into the OMOP CDM. Each job is described in [CDM tables](cdm/index.md).
3. **Derive and clean** — observation periods, eras and the cleaning rules are applied
   after the clinical tables are loaded. See [Derived tables and cleaning](cleaning.md).
4. **Vocabulary** — standard concepts come from an OHDSI Athena release; local codes
   are mapped through `SOURCE_TO_CONCEPT_MAP`. See [Vocabularies](vocabularies.md).
5. **Quality assessment** — every release is checked with the DARWIN EU® toolkit
   (Achilles, DataQualityDashboard, CdmOnboarding, DrugExposureDiagnostics,
   DashboardExport) before it is delivered.

## Contents

- [Source systems](sources.md)
- [CDM tables](cdm/index.md) — per-table mapping, generated from the ETL code
- [Derived tables and cleaning](cleaning.md)
- [Local vocabulary jobs](vocabulary-jobs.md)
- [Vocabularies](vocabularies.md)
- [Known limitations](limitations.md)
- [Releases](releases.md)
