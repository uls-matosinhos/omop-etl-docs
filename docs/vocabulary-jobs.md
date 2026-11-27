# Local vocabulary jobs

Jobs that register the local codes of each source system as site concepts and vocabularies
(see [Vocabularies](vocabularies.md)).

| Job | Writes | Reads |
|---|---|---|
| `aux_chnm_to_concept` | `concept` | `aux.chnm` |
| `aux_chnm_to_vocabulary_concept` | `concept` | `aux.chnm` |
| `aux_medicamento_route_to_concept` | `concept` | `aux.medicamento` |
| `aux_medicamento_route_to_vocabulary_concept` | `concept` | `aux.medicamento` |
| `aux_medicamento_to_concept` | `concept` | `aux.medicamento` |
| `aux_medicamento_to_vocabulary_concept` | `concept` | `aux.medicamento` |
| `clinidata_new_rubrica_to_concept` | `concept` | `clinidata.dtw_test_result`, `clinidata.tbw_ex_test` |
| `clinidata_new_rubrica_to_vocabulary_concept` | `concept` |  |
| `clinidata_tbarubver_to_concept` | `concept` | `clinidata_sbe.tbarubver`, `clinidata_sbe.tbarubrica` |
| `clinidata_tbarubver_to_vocabulary_concept` | `concept` | `clinidata_sbe.tbarubver` |
| `sgd_cli_diario_to_concept` | `concept` | `sgd.ide_identificacao` |
| `sgd_cli_diario_to_vocabulary_concept` | `concept` | `sgd.ide_identificacao` |
| `sgd_ide_identificacao_sexo_to_concept` | `concept` | `sgd.ide_identificacao` |
| `sgd_ide_identificacao_sexo_to_vocabulary_concept` | `concept` | `sgd.ide_identificacao` |
| `sgd_int_historia_clinica_to_concept` | `concept` | `sgd.int_historia_clinica` |
| `sgd_int_historia_clinica_to_vocabulary_concept` | `concept` | `sgd.int_historia_clinica` |
| `sgd_int_transferencias_to_concept` | `concept` | `sgd.urg_altas`, `sgd.con_registadas`, `sgd.hdi_sessoes`, `sgd.ide_rad_episodios`, `sgd.int_transferencias`, `sgd.blo_registo`, `sgd.sys_especialidades` |
| `sgd_int_transferencias_to_vocabulary_concept` | `concept` | `sgd.int_transferencias` |
| `sgd_sys_actos_med_to_concept` | `concept` | `sgd.sys_actos_med` |
| `sgd_sys_actos_med_to_vocabulary_concept` | `concept` | `sgd.sys_actos_med` |
| `sgd_sys_destinos_to_concept` | `concept` | `sgd.sys_destinos` |
| `sgd_sys_destinos_to_vocabulary_concept` | `concept` | `sgd.sys_destinos` |
| `sgd_sys_diagnosticos_doente_to_concept` | `concept` | `sgd.sys_diagnosticos_doente` |
| `sgd_sys_diagnosticos_doente_to_vocabulary_concept` | `concept` | `sgd.sys_diagnosticos_doente` |
| `sgd_sys_diagnosticos_icd10_to_concept` | `concept` | `sgd.sys_diagnosticos` |
| `sgd_sys_diagnosticos_icd10_to_vocabulary_concept` | `concept` | `sgd.sys_diagnosticos` |
| `sgd_sys_diagnosticos_icd9_to_concept` | `concept` | `sgd.sys_diagnosticos` |
| `sgd_sys_diagnosticos_icd9_to_vocabulary_concept` | `concept` | `sgd.sys_diagnosticos` |
| `sgd_sys_dominios_to_concept` | `concept` | `sgd.sys_dominios` |
| `sgd_sys_dominios_to_vocabulary_concept` | `concept` | `sgd.sys_dominios` |
| `sgd_sys_especialidades_to_concept` | `concept` | `sgd.sys_especialidades` |
| `sgd_sys_especialidades_to_vocabulary_concept` | `concept` | `sgd.sys_especialidades` |
| `sgd_sys_items_documento_to_concept` | `concept` | `sgd.sys_items_documento` |
| `sgd_sys_items_documento_to_vocabulary_concept` | `concept` | `sgd.sys_items_documento` |
| `sgd_sys_novas_especialidades_to_concept` | `concept` | `sgd.sys_novas_especialidades` |
| `sgd_sys_novas_especialidades_to_vocabulary_concept` | `concept` | `sgd.sys_novas_especialidades` |
| `sgd_sys_procedimentos_icd10_to_concept` | `concept` | `sgd.sys_procedimentos` |
| `sgd_sys_procedimentos_icd10_to_vocabulary_concept` | `concept` | `sgd.sys_procedimentos` |
| `sgd_sys_procedimentos_icd9_to_concept` | `concept` | `sgd.sys_procedimentos` |
| `sgd_sys_procedimentos_icd9_to_vocabulary_concept` | `concept` | `sgd.sys_procedimentos` |
| `sgd_sys_proveniencias_to_concept` | `concept` | `sgd.sys_proveniencias` |
| `sgd_sys_proveniencias_to_vocabulary_concept` | `concept` | `sgd.sys_proveniencias` |
| `sgicm_ph_cito_preparacao_drug_to_concept` | `concept` | `sgicm.ph_medicamentos` |
| `sgicm_ph_cito_preparacao_drug_to_vocabulary_concept` | `concept` | `sgicm.ph_medicamentos` |
| `sgicm_ph_cito_preparacao_protocolo_to_concept` | `concept` | `sgicm.ph_cito_preparacao` |
| `sgicm_ph_cito_preparacao_route_to_concept` | `concept` | `sgicm.ph_cito_protocolo_pres` |
| `sgicm_ph_cito_preparacao_route_to_vocabulary_concept` | `concept` | `sgicm.ph_cito_protocolo_pres` |
| `sgicm_ph_prescricoes_protocolo_to_concept` | `concept` | `sgicm.ph_medicamentos` |
| `sinus_cli_items_resultado_to_concept` | `concept` | `sinus.cli_items_resultado` |
| `sinus_cli_items_resultado_to_vocabulary_concept` | `concept` | `sinus.cli_items_resultado` |
| `sinus_cli_items_resultado_unit_to_concept` | `concept` | `sinus.cli_items_resultado` |
| `sinus_cli_items_resultado_unit_to_vocabulary_concept` | `concept` | `sinus.cli_items_resultado` |
| `sinus_cli_prog_consultas_to_concept` | `concept` | `sinus.cli_prog_consultas` |
| `sinus_cli_prog_consultas_to_vocabulary_concept` | `concept` | `sinus.cli_prog_consultas` |
| `sinus_cli_prog_registo_to_concept` | `concept` | `sinus.sys_tipo_dados` |
| `sinus_cli_prog_registo_to_vocabulary_concept` | `concept` | `sinus.sys_tipo_dados` |
| `sinus_med_soap_to_concept` | `concept` | `sinus.med_soap` |
| `sinus_med_soap_to_vocabulary_concept` | `concept` | `sinus.med_soap` |
| `sinus_sam_consultas_to_concept` | `concept` | `sinus.sam_consultas` |
| `sinus_sam_consultas_to_vocabulary_concept` | `concept` | `sinus.sam_consultas` |
| `del_stc_to_concept_ancestor` | `concept_ancestor` |  |
| `stc_to_concept_ancestor` | `concept_ancestor` |  |
| `del_stc_to_concept_relationship` | `concept_relationship` |  |
| `stc_to_concept_relationship` | `concept_relationship` |  |
| `stc_to_concept_relationship_mapped_from` | `concept_relationship` |  |
| `aux_chnm_to_vocabulary` | `vocabulary` | `aux.chnm` |
| `aux_medicamento_route_to_vocabulary` | `vocabulary` | `aux.medicamento` |
| `aux_medicamento_to_vocabulary` | `vocabulary` | `aux.medicamento` |
| `clinidata_new_rubrica_to_vocabulary` | `vocabulary` |  |
| `clinidata_tbarubver_to_vocabulary` | `vocabulary` | `clinidata_sbe.tbarubver` |
| `sgd_cli_diario_to_vocabulary` | `vocabulary` | `sgd.cli_diario` |
| `sgd_ide_identificacao_sexo_to_vocabulary` | `vocabulary` | `sgd.ide_identificacao` |
| `sgd_int_historia_clinica_to_vocabulary` | `vocabulary` | `sgd.int_historia_clinica` |
| `sgd_int_transferencias_to_vocabulary` | `vocabulary` | `sgd.int_transferencias` |
| `sgd_sys_actos_med_to_vocabulary` | `vocabulary` | `sgd.sys_actos_med` |
| `sgd_sys_destinos_to_vocabulary` | `vocabulary` | `sgd.sys_destinos` |
| `sgd_sys_diagnosticos_doente_to_vocabulary` | `vocabulary` | `sgd.sys_diagnosticos_doente` |
| `sgd_sys_diagnosticos_icd10_to_vocabulary` | `vocabulary` | `sgd.sys_diagnosticos` |
| `sgd_sys_diagnosticos_icd9_to_vocabulary` | `vocabulary` | `sgd.sys_diagnosticos` |
| `sgd_sys_dominios_to_vocabulary` | `vocabulary` | `sgd.sys_dominios` |
| `sgd_sys_especialidades_to_vocabulary` | `vocabulary` | `sgd.sys_especialidades` |
| `sgd_sys_items_documento_to_vocabulary` | `vocabulary` | `sgd.sys_items_documento` |
| `sgd_sys_novas_especialidades_to_vocabulary` | `vocabulary` | `sgd.sys_novas_especialidades` |
| `sgd_sys_procedimentos_icd10_to_vocabulary` | `vocabulary` | `sgd.sys_diagnosticos` |
| `sgd_sys_procedimentos_icd9_to_vocabulary` | `vocabulary` | `sgd.sys_diagnosticos` |
| `sgd_sys_proveniencias_to_vocabulary` | `vocabulary` | `sgd.sys_proveniencias` |
| `sgicm_ph_cito_preparacao_drug_to_vocabulary` | `vocabulary` | `sgicm.ph_medicamentos` |
| `sgicm_ph_cito_preparacao_route_to_vocabulary` | `vocabulary` | `sgicm.ph_cito_protocolo_pres` |
| `sinus_cli_items_resultado_to_vocabulary` | `vocabulary` | `sinus.cli_items_resultado` |
| `sinus_cli_items_resultado_unit_to_vocabulary` | `vocabulary` | `sinus.cli_items_resultado` |
| `sinus_cli_prog_consultas_to_vocabulary` | `vocabulary` | `sinus.cli_prog_consultas` |
| `sinus_cli_prog_registo_to_vocabulary` | `vocabulary` | `sinus.sys_tipo_dados` |
| `sinus_med_soap_to_vocabulary` | `vocabulary` | `sinus.med_soap` |
| `sinus_sam_consultas_to_vocabulary` | `vocabulary` | `sinus.sam_consultas` |
