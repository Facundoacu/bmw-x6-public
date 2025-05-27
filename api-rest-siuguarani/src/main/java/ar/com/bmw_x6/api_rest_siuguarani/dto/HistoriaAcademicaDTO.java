package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class HistoriaAcademicaDTO {
    private Integer idHistAcademica;
    private Integer idAlumno;
    private Integer idMateria;
    private String materia;
    private Integer notaCursada;
    private Boolean promocion;
    private ExamenDTO examen;
}
