package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class CarreraDTO {
    private Integer idCarrera;
    private String nombre;
    private Integer duracion;
    private List<MateriaDTO> materias;
}