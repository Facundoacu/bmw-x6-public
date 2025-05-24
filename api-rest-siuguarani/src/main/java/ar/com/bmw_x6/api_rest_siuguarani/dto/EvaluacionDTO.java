package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class EvaluacionDTO {
    private String materia;
    private String fecha;
    private int inscriptos;
    private String mesaEvaluadora;
    private String acta;
}