package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class FacultadDTO {
    private Integer idFacultad;
    private String nombre;
    private String dirSede;
    private List<CarreraDTO> carreras;
}