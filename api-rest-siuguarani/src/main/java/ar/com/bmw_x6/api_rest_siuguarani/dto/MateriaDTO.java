package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class MateriaDTO {
    private Integer idMateria;
    private Integer cuatrimestre;
    private String nombre;
    private List<MateriaDTO> correlativas;
}