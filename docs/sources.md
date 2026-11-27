# Source systems

| Source | System | Content used in the CDM |
|---|---|---|
| SGD | SClínico Hospitalar (SPMS) | patients, admissions, consultations, emergency episodes, diagnoses, procedures, prescriptions, clinical notes, deaths |
| SINUS | SClínico Cuidados Primários (SPMS) | primary care patients, consultations, problems (ICPC-2), prescriptions, results, notes, deaths |
| SAPE | Nursing information system (SPMS) | nursing notes and status records |
| ENFIN / INFARMED | SClínico reference tables | drug and medicinal product reference data |
| SGICM | Hospital pharmacy (Glintt) | inpatient and ambulatory dispensing, chemotherapy preparations and protocols |
| Clinidata (legacy) | Laboratory information system | laboratory results |
| Clinidata (current) | Laboratory information system (MaxData) | laboratory results and test catalogue |
| ACSS-GDH | National DRG/costing reference | diagnosis-related group reference data |

## Patient identity

Persons are identified by the **regional patient identifier** (NIR, 9 digits),
which is shared by the hospital and primary care systems. A person present in
both SClínico Hospitalar and SINUS is loaded once.

Records are excluded at extraction when the patient has no valid regional
identifier, or a date of birth before 1900-01-01 or in the future.

## Not included

- BSimple / PatientCare (BUnity) is not part of the CDM.
- Free-text notes are loaded as `NOTE` records; no NLP is applied.
