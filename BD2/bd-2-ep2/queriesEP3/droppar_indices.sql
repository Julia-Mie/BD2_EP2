DROP INDEX indice_nomepac ON hospital.paciente;
DROP INDEX indice_cpficol ON hospital.paciente;
DROP INDEX indice_telefonepac ON hospital.paciente;

DROP INDEX indice_nomem ON hospital.medico;
DROP INDEX indice_telefonem ON hospital.medico;

DROP INDEX indice_nome ON hospital.doenca;

DROP INDEX indice_nomee ON hospital.especialidade;

DROP INDEX indice_diasemana ON hospital.agenda;
DROP INDEX indice_crm_agenda ON hospital.agenda;

DROP INDEX indice_idesp_exerce ON hospital.exerce_esp;
DROP INDEX indice_crm_exerce ON hospital.exerce_esp;

DROP INDEX indice_dataconsulta ON hospital.consulta;
DROP INDEX indice_crm_consulta ON hospital.consulta;
DROP INDEX indice_idpac_consulta ON hospital.consulta;
DROP INDEX indice_idesp_consulta ON hospital.consulta;

DROP INDEX indice_idcon_diag ON hospital.diagnostico;

DROP INDEX indice_iddiagnostico_diagdoenca ON hospital.diag_doenca;
DROP INDEX indice_iddoenca_diagdoenca ON hospital.diag_doenca;
