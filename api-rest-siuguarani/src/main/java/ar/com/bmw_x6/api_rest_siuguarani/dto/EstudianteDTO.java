package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.Date;

import lombok.Data;

@Data
public class EstudianteDTO {
    private Integer LU;
    private String DNI;
    private String apellido;
    private String nombre;
    private String email;
    private Date fechaNacimiento;
    private String localidadOrigen;
}